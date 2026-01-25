#!/usr/bin/env python3
"""
HyUIML to PNG Renderer

Renders HyUIML templates to PNG images for visual preview.
Each PNG is saved with the same name and path as the source .hyuiml file.

Features:
    - Smart caching: skips already-rendered PNGs that are up-to-date
    - Dependency tracking: re-renders when CSS, components, or widgets change
    - Parallel rendering for faster batch processing
    - Recursive directory scanning for v1.5.0 page structure

Directory Structure Supported:
    pages/main-layout/**/*.hyuiml  -> Main layout content pages
    pages/standalone/**/*.hyuiml   -> Standalone full-screen pages
    pages/*.hyuiml                 -> Legacy root pages
    pages/_old/**                  -> Skipped (archived pages)
    hud/**/*.hyuiml                -> HUD overlay files
    widgets/*.hyuiml               -> Reusable widget templates
    components/*.hyuiml            -> Atomic UI components

Requirements:
    pip install playwright
    playwright install chromium

Usage:
    python render_hyuiml_to_png.py                     # Render only out-of-date files
    python render_hyuiml_to_png.py --force             # Force re-render all files
    python render_hyuiml_to_png.py --dry-run           # Preview what would be rendered
    python render_hyuiml_to_png.py --target <name>     # Render specific file (partial match)
    python render_hyuiml_to_png.py --pages-only        # Render only pages and HUDs
    python render_hyuiml_to_png.py --width 1920        # Set viewport width (default: 1280)
    python render_hyuiml_to_png.py --height 720        # Set viewport height (default: 720)
    python render_hyuiml_to_png.py --scale 2           # Device scale factor (default: 1)
    python render_hyuiml_to_png.py --dark-bg           # Use dark background (default)
    python render_hyuiml_to_png.py --transparent       # Use transparent background
    python render_hyuiml_to_png.py --parallel          # Enable parallel rendering
    python render_hyuiml_to_png.py --verbose           # Show detailed cache status
"""

import argparse
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
from concurrent.futures import ProcessPoolExecutor, as_completed
import multiprocessing
from enum import Enum, auto

# ============================================================================
# Configuration
# ============================================================================

# Allow override via environment variable, otherwise use script's parent directory
VISUAL_DIR = Path(os.environ.get('HYUIML_VISUAL_DIR', Path(__file__).parent)).resolve()
PROJECT_ROOT = VISUAL_DIR.parent.parent.parent  # Go up to LordOfTheTales
COMPONENTS_DIR = VISUAL_DIR / "components"
WIDGETS_DIR = VISUAL_DIR / "widgets"
LAYOUTS_DIR = VISUAL_DIR / "layouts"
PAGES_DIR = VISUAL_DIR / "pages"
HUD_DIR = VISUAL_DIR / "hud"
STYLES_DIR = VISUAL_DIR / "styles"

# New page structure directories (v1.5.0 layout)
PAGES_MAIN_LAYOUT_DIR = PAGES_DIR / "main-layout"
PAGES_CHAR_CREATION_DIR = PAGES_DIR / "character-creation-layout"
PAGES_STANDALONE_DIR = PAGES_DIR / "standalone"
PAGES_OLD_DIR = PAGES_DIR / "_old"  # Archived pages to skip

# Directories to skip during recursive discovery
SKIP_DIRECTORIES = {"_old", "__pycache__", ".git"}

# Template patterns (same as compile_hyuiml.py)
MANIFEST_PATTERN = re.compile(r'<!--@manifest\s*(.*?)-->', re.DOTALL)
MANIFEST_FIELD_PATTERN = re.compile(r'@(\w+):\s*(.+)')
# Allow both slash and colon as separator for component/widget
COMPONENT_INCLUDE_PATTERN = re.compile(r'\{\{@component(?:/|:)([^:}]+)(?::([^}]*))?\}\}')
WIDGET_INCLUDE_PATTERN = re.compile(r'\{\{@widget(?:/|:)([^:}]+)(?::([^}]*))?\}\}')
SLOT_PATTERN = re.compile(r'\{\{\$(\w+)(?:\|([^}]*))?\}\}')
# Improved pattern to support expressions and optional {{else}}
CONDITIONAL_PATTERN = re.compile(r'\{\{#if\s+(.+?)\}\}(.*?)(?:\{\{else\}\}(.*?))?\{\{/if\}\}', re.DOTALL)
COMPONENT_HEADER_PATTERN = re.compile(r'<!--@component:.*?-->\s*', re.DOTALL)
WIDGET_HEADER_PATTERN = re.compile(r'<!--@widget:.*?-->\s*', re.DOTALL)

# Default viewport
DEFAULT_WIDTH = 1280
DEFAULT_HEIGHT = 720
DEFAULT_SCALE = 1


# ============================================================================
# Cache Status Enum
# ============================================================================

class CacheStatus(Enum):
    """Reason why a file needs rendering or can be skipped."""
    UP_TO_DATE = auto()           # PNG exists and is newer than all dependencies
    MISSING_PNG = auto()           # PNG file doesn't exist
    SOURCE_MODIFIED = auto()       # Source .hyuiml is newer than PNG
    STYLE_MODIFIED = auto()        # CSS styles are newer than PNG
    COMPONENT_MODIFIED = auto()    # A referenced component was modified
    WIDGET_MODIFIED = auto()       # A referenced widget was modified
    FORCED = auto()                # Force flag was specified


# ============================================================================
# Dependency Tracker
# ============================================================================

class DependencyTracker:
    """Tracks modification times and dependencies for cache invalidation."""
    
    def __init__(self, cache: 'TemplateCache'):
        self.cache = cache
        self._style_mtime: Optional[float] = None
        self._component_mtimes: Dict[str, float] = {}
        self._widget_mtimes: Dict[str, float] = {}
        self._load_dependency_mtimes()
    
    def _load_dependency_mtimes(self):
        """Load modification times for all dependency files."""
        # Get latest style modification time
        # Include both bundled CSS and individual module files for dependency tracking
        style_files = []
        
        # Core CSS files
        for css_file in [
            STYLES_DIR / "base-theme.css",
            STYLES_DIR / "lotr-theme.css",
            STYLES_DIR / "lotr-theme.bundle.css",  # Bundled output
            STYLES_DIR / "lotr-theme.src.css",     # Master import file
            STYLES_DIR / "tokens.css",             # CSS variables
            COMPONENTS_DIR / "components.css",
        ]:
            if css_file.exists():
                style_files.append(css_file.stat().st_mtime)
        
        # Include modular CSS files in styles/modules/
        modules_dir = STYLES_DIR / "modules"
        if modules_dir.exists():
            for css_file in modules_dir.glob("*.css"):
                style_files.append(css_file.stat().st_mtime)
        
        self._style_mtime = max(style_files) if style_files else 0
        
        # Get component modification times
        if COMPONENTS_DIR.exists():
            for file in COMPONENTS_DIR.rglob("*.hyuiml"):
                if any(part in SKIP_DIRECTORIES for part in file.parts):
                    continue
                rel_path = file.relative_to(COMPONENTS_DIR)
                name = str(rel_path.with_suffix('')).replace('\\', '/')
                self._component_mtimes[name] = file.stat().st_mtime
        
        # Get layout modification times (as components)
        if LAYOUTS_DIR.exists():
            for file in LAYOUTS_DIR.rglob("*.hyuiml"):
                if any(part in SKIP_DIRECTORIES for part in file.parts):
                    continue
                rel_path = file.relative_to(LAYOUTS_DIR)
                name = "layouts/" + str(rel_path.with_suffix('')).replace('\\', '/')
                self._component_mtimes[name] = file.stat().st_mtime
        
        # Get widget modification times
        if WIDGETS_DIR.exists():
            for file in WIDGETS_DIR.rglob("*.hyuiml"):
                if any(part in SKIP_DIRECTORIES for part in file.parts):
                    continue
                rel_path = file.relative_to(WIDGETS_DIR)
                name = str(rel_path.with_suffix('')).replace('\\', '/')
                self._widget_mtimes[name] = file.stat().st_mtime
    
    def get_referenced_components(self, content: str) -> Set[str]:
        """Extract component names referenced in content."""
        return {m.group(1) for m in COMPONENT_INCLUDE_PATTERN.finditer(content)}
    
    def get_referenced_widgets(self, content: str) -> Set[str]:
        """Extract widget names referenced in content."""
        return {m.group(1) for m in WIDGET_INCLUDE_PATTERN.finditer(content)}
    
    def check_cache_status(self, hyuiml_file: 'HyUIMLFile', force: bool = False) -> Tuple[CacheStatus, str]:
        """
        Check if a file needs rendering or is up-to-date.
        Returns (status, reason_message).
        """
        if force:
            return CacheStatus.FORCED, "force flag specified"
        
        png_path = hyuiml_file.png_path
        source_path = hyuiml_file.path
        
        # Check if PNG exists
        if not png_path.exists():
            return CacheStatus.MISSING_PNG, "PNG does not exist"
        
        png_mtime = png_path.stat().st_mtime
        source_mtime = source_path.stat().st_mtime
        
        # Check if source is newer
        if source_mtime > png_mtime:
            return CacheStatus.SOURCE_MODIFIED, "source file modified"
        
        # Check if styles are newer
        if self._style_mtime and self._style_mtime > png_mtime:
            return CacheStatus.STYLE_MODIFIED, "CSS styles modified"
        
        # For pages/HUDs, check referenced components and widgets
        # Include new page types: page-main, page-standalone
        if hyuiml_file.file_type in ('page', 'page-main', 'page-standalone', 'hud'):
            try:
                content = source_path.read_text(encoding='utf-8')
                
                # Check referenced components
                for comp_name in self.get_referenced_components(content):
                    comp_mtime = self._component_mtimes.get(comp_name)
                    if comp_mtime and comp_mtime > png_mtime:
                        return CacheStatus.COMPONENT_MODIFIED, f"component '{comp_name}' modified"
                
                # Check referenced widgets
                for widget_name in self.get_referenced_widgets(content):
                    widget_mtime = self._widget_mtimes.get(widget_name)
                    if widget_mtime and widget_mtime > png_mtime:
                        return CacheStatus.WIDGET_MODIFIED, f"widget '{widget_name}' modified"
                    
                    # Widgets can include components, check those too
                    widget_content = self.cache.get_widget(widget_name)
                    if widget_content:
                        for comp_name in self.get_referenced_components(widget_content):
                            comp_mtime = self._component_mtimes.get(comp_name)
                            if comp_mtime and comp_mtime > png_mtime:
                                return CacheStatus.COMPONENT_MODIFIED, f"component '{comp_name}' (via widget '{widget_name}') modified"
            except Exception:
                # If we can't read the file, re-render to be safe
                return CacheStatus.SOURCE_MODIFIED, "unable to check dependencies"
        
        # For widgets, check referenced components
        elif hyuiml_file.file_type == 'widget':
            try:
                content = source_path.read_text(encoding='utf-8')
                for comp_name in self.get_referenced_components(content):
                    comp_mtime = self._component_mtimes.get(comp_name)
                    if comp_mtime and comp_mtime > png_mtime:
                        return CacheStatus.COMPONENT_MODIFIED, f"component '{comp_name}' modified"
            except Exception:
                return CacheStatus.SOURCE_MODIFIED, "unable to check dependencies"
        
        return CacheStatus.UP_TO_DATE, "up to date"


# ============================================================================
# Data Classes
# ============================================================================

@dataclass
class Manifest:
    """Parsed manifest header from a page/hud file."""
    id: str
    version: str = "1.0.0"
    styles: List[str] = field(default_factory=list)
    description: str = ""
    
    @classmethod
    def from_content(cls, content: str) -> Optional['Manifest']:
        match = MANIFEST_PATTERN.search(content)
        if not match:
            return None
        
        manifest_text = match.group(1)
        fields = {}
        
        for field_match in MANIFEST_FIELD_PATTERN.finditer(manifest_text):
            key = field_match.group(1)
            value = field_match.group(2).strip()
            fields[key] = value
        
        if 'id' not in fields:
            return None
        
        styles = []
        if 'styles' in fields:
            styles = [s.strip() for s in fields['styles'].split(',')]
        
        return cls(
            id=fields['id'],
            version=fields.get('version', '1.0.0'),
            styles=styles,
            description=fields.get('description', '')
        )


# ============================================================================
# Template Cache
# ============================================================================

class TemplateCache:
    """Caches loaded templates for reuse."""
    
    def __init__(self):
        self.components: Dict[str, str] = {}
        self.widgets: Dict[str, str] = {}
        self._load_templates()
    
    def _load_templates(self):
        # Load components (recursive)
        if COMPONENTS_DIR.exists():
            for file in COMPONENTS_DIR.rglob("*.hyuiml"):
                # Skip hidden/old
                if any(part in SKIP_DIRECTORIES for part in file.parts):
                    continue
                    
                rel_path = file.relative_to(COMPONENTS_DIR)
                # Name is path without extension, converting \ to / (for Windows compatibility)
                name = str(rel_path.with_suffix('')).replace('\\', '/')
                
                content = file.read_text(encoding='utf-8')
                content = COMPONENT_HEADER_PATTERN.sub('', content)
                self.components[name] = content.strip()
        
        # Load layouts (treated as components with 'layouts/' prefix)
        if LAYOUTS_DIR.exists():
            for file in LAYOUTS_DIR.rglob("*.hyuiml"):
                if any(part in SKIP_DIRECTORIES for part in file.parts):
                    continue
                
                rel_path = file.relative_to(LAYOUTS_DIR)
                name = "layouts/" + str(rel_path.with_suffix('')).replace('\\', '/')
                
                content = file.read_text(encoding='utf-8')
                # Layouts can use component headers too
                content = COMPONENT_HEADER_PATTERN.sub('', content)
                self.components[name] = content.strip()

        # Load widgets (recursive)
        if WIDGETS_DIR.exists():
            for file in WIDGETS_DIR.rglob("*.hyuiml"):
                if any(part in SKIP_DIRECTORIES for part in file.parts):
                    continue

                rel_path = file.relative_to(WIDGETS_DIR)
                name = str(rel_path.with_suffix('')).replace('\\', '/')
                
                content = file.read_text(encoding='utf-8')
                content = WIDGET_HEADER_PATTERN.sub('', content)
                self.widgets[name] = content.strip()
    
    def get_component(self, name: str) -> Optional[str]:
        return self.components.get(name)
    
    def get_widget(self, name: str) -> Optional[str]:
        return self.widgets.get(name)


# ============================================================================
# Template Compiler (simplified from compile_hyuiml.py)
# ============================================================================

class HyUIMLCompiler:
    """Compiles HyUIML templates with template resolution."""
    
    def __init__(self, cache: TemplateCache):
        self.cache = cache
        self._recursion_depth = 0
        self._max_recursion = 10
    
    def compile(self, content: str) -> str:
        """Compile template, resolving all includes."""
        # Remove manifest header
        content = MANIFEST_PATTERN.sub('', content).strip()
        
        # Resolve widgets then components
        content = self._resolve_widgets(content, {})
        content = self._resolve_components(content, {})
        
        # Process conditionals and clean unfilled slots
        content = self._process_conditionals(content)
        content = self._clean_unfilled_slots(content)
        
        return content.strip()
    
    def _resolve_widgets(self, content: str, parent_params: Dict[str, str]) -> str:
        self._recursion_depth += 1
        if self._recursion_depth > self._max_recursion:
            self._recursion_depth -= 1
            return content
        
        def replace_widget(name, params_str, original_match):
            # Normalize name: strip extension and common prefixes
            name = name.replace('\\', '/')
            if name.endswith('.hyuiml'):
                name = name[:-7]
            if name.startswith('widgets/'):
                name = name[8:]

            widget_template = self.cache.get_widget(name)
            if not widget_template:
                return f'<div class="error">Widget not found: {name}</div>'
            
            params = self._parse_params(params_str, parent_params)
            result = self._fill_slots(widget_template, params)
            # Recursively resolve nested items
            result = self._resolve_widgets(result, params)
            result = self._resolve_components(result, params)
            return result
        
        content = self._process_tags_robust(content, "widget", replace_widget)
        self._recursion_depth -= 1
        return content
    
    def _resolve_components(self, content: str, parent_params: Dict[str, str]) -> str:
        self._recursion_depth += 1
        if self._recursion_depth > self._max_recursion:
            self._recursion_depth -= 1
            return content

        def replace_component(name, params_str, original_match):
            # Normalize name: strip extension and common prefixes
            name = name.replace('\\', '/')
            if name.endswith('.hyuiml'):
                name = name[:-7]
            if name.startswith('components/'):
                name = name[11:]

            comp_template = self.cache.get_component(name)
            if not comp_template:
                return f'<span class="error">Component not found: {name}</span>'
            
            params = self._parse_params(params_str, parent_params)
            result = self._fill_slots(comp_template, params)
            
            # Recursively resolve widgets and components
            result = self._resolve_widgets(result, params)
            result = self._resolve_components(result, params)
            return result
        
        content = self._process_tags_robust(content, "component", replace_component)
        self._recursion_depth -= 1
        return content

    def _process_tags_robust(self, content: str, tag_type: str, callback) -> str:
        """
        Robustly find and replace tags like {{@type/name:params}} handling nested braces.
        Replaces regex approach which fails on nested JSON in params.
        """
        # Supports both / and : separators (e.g. {{@component/name}} or {{@component:name}})
        markers = [f"{{{{@{tag_type}/", f"{{{{@{tag_type}:"]
        
        search_start = 0
        while True:
            # Find earliest occurrence of any valid marker
            start_idx = -1
            active_marker = ""
            
            for marker in markers:
                idx = content.find(marker, search_start)
                if idx != -1:
                    if start_idx == -1 or idx < start_idx:
                        start_idx = idx
                        active_marker = marker
            
            if start_idx == -1:
                break
            
            # Find the balanced closing }}
            # Skip the initial marker length roughly, but we need to track braces carefully
            # The marker contains {{ which is depth 2
            idx = start_idx + 2
            brace_depth = 2
            end_idx = -1
            
            for i in range(idx, len(content)):
                char = content[i]
                if char == '{':
                    brace_depth += 1
                elif char == '}':
                    brace_depth -= 1
                    if brace_depth == 0:
                        end_idx = i + 1
                        break
            
            if end_idx == -1:
                # Unbalanced or unterminated, skip this start marker and continue search
                search_start = start_idx + len(active_marker)
                continue
                
            # Extract content: {{@type/NAME:PARAMS}} or {{@type:NAME:PARAMS}}
            full_tag = content[start_idx:end_idx]
            # Strip prefix (marker) and suffix }}
            inner = full_tag[len(active_marker):-2] 
            
            # If the marker was colon based ({{@component:), the name starts immediately.
            # If slash based ({{@component/), same.
            # The inner part is now "NAME:PARAMS" or "NAME PARAMS" or just "NAME"
            
            # Hybrid splitting logic: Find first separator (colon or whitespace)
            inner = inner.strip()
            import re
            match = re.search(r'[\s:]', inner)
            
            if match:
                sep_idx = match.start()
                name = inner[:sep_idx]
                # If separator was colon, we skip it.
                if inner[sep_idx] == ':':
                    params_str = inner[sep_idx+1:]
                else:
                    # Separator is whitespace. Params start after that.
                    params_str = inner[sep_idx:]
            else:
                name = inner
                params_str = ""
            
            replacement = callback(name, params_str, full_tag)
            
            # construct new content
            content = content[:start_idx] + replacement + content[end_idx:]
            
            # Continue searching
            search_start = start_idx if len(replacement) < len(full_tag) else start_idx + len(replacement)
            
        return content

    def _parse_params(self, params_str: str, context: Dict[str, str] = None) -> Dict[str, str]:
        """Parse strict comma-separated key=value pairs, respecting nested braces/quotes."""
        params = {}
        context = context or {}
        if not params_str:
            return params
        
        # Heuristic: If newlines are present, assume newline-delimited (allows commas in values)
        # Otherwise, assume comma-delimited (backward compatibility)
        if '\n' in params_str:
            parts = self._split_ignoring_nesting(params_str, '\n')
            # Filter out empty lines (e.g. indentation only)
            parts = [p.strip() for p in parts if p.strip()]
        else:
            parts = self._split_ignoring_nesting(params_str, ',')

        for pair in parts:
            if '=' in pair:
                key, value = pair.split('=', 1)
                key = key.strip()
                value = value.strip()
                if value.startswith('$'):
                    var_name = value[1:]
                    value = context.get(var_name, value)
                params[key] = value
        
        return params

    def _split_ignoring_nesting(self, text: str, delimiter: str) -> List[str]:
        parts = []
        current = []
        depth_b = 0 # []
        depth_c = 0 # {}
        quote = None
        
        for char in text:
            if quote:
                if char == quote:
                    quote = None
                current.append(char)
            elif char in '"\'':
                quote = char
                current.append(char)
            elif char == '[':
                depth_b += 1
                current.append(char)
            elif char == ']':
                depth_b -= 1
                current.append(char)
            elif char == '{':
                depth_c += 1
                current.append(char)
            elif char == '}':
                depth_c -= 1
                current.append(char)
            elif char == delimiter and depth_b == 0 and depth_c == 0:
                parts.append("".join(current))
                current = []
            else:
                current.append(char)
        if current:
            parts.append("".join(current))
        return parts

    def _fill_slots(self, template: str, params: Dict[str, str]) -> str:
        # 1. Process conditionals
        def process_conditional(match):
            expr = match.group(1).strip()
            true_content = match.group(2)
            else_content = match.group(3) if match.lastindex >= 3 else ""
            
            # Simple expression parser
            is_true = False
            
            # Remove $ prefix if present for compatibility
            if expr.startswith('$'):
                expr = expr[1:]
                
            # Check for equality (key == "value")
            if '==' in expr:
                left, right = [x.strip() for x in expr.split('==', 1)]
                # Handle quoted strings
                right = right.strip('"').strip("'")
                val = params.get(left, "")
                # Clean variable value too just in case
                is_true = (str(val) == right)
            elif '!=' in expr:
                left, right = [x.strip() for x in expr.split('!=', 1)]
                right = right.strip('"').strip("'")
                val = params.get(left, "")
                is_true = (str(val) != right)
            else:
                # Truthiness check
                val = params.get(expr)
                is_true = bool(val and str(val).lower() != 'false')
            
            if is_true:
                return true_content
            return else_content or ""
        
        # Apply nested conditionals support by running until no changes
        # Use negative lookahead to find innermost conditionals (those not containing {{#if inside)
        INNER_CONDITIONAL = re.compile(r'\{\{#if\s+(.+?)\}\}((?:(?!\{\{#if).)*?)(?:\{\{else\}\}((?:(?!\{\{#if).)*?))?\{\{/if\}\}', re.DOTALL)
        
        while True:
            new_template = INNER_CONDITIONAL.sub(process_conditional, template)
            if new_template == template:
                break
            template = new_template

        # 2. Process foreach loops ({{#each $array}}...{{/each}})
        # Handle nested loops by processing innermost first
        INNER_EACH = re.compile(r'\{\{#each\s+\$(\w+)\}\}((?:(?!\{\{#each).)*?)\{\{/each\}\}', re.DOTALL)
        
        def process_each(match):
            var_name = match.group(1)
            inner_template = match.group(2)
            
            raw_data = params.get(var_name, "[]")
            data_list = self._parse_hson(raw_data)
            
            if not isinstance(data_list, list):
                return ""
            
            output = []
            for item in data_list:
                # Merge item params (with local scope precedence)
                item_params = params.copy()
                if isinstance(item, dict):
                    for k, v in item.items():
                        item_params[k] = str(v)
                
                # Recursively fill slots in the inner template
                chunk = self._fill_slots(inner_template, item_params)
                output.append(chunk)
            
            return "".join(output)
            
        while True:
            new_template = INNER_EACH.sub(process_each, template)
            if new_template == template:
                break
            template = new_template
        
        # 3. Process slots
        def replace_slot(match):
            slot_name = match.group(1)
            default_value = match.group(2) or ""
            value = params.get(slot_name, default_value)
            if value.startswith('$'):
                return f"{{{{${value[1:]}}}}}"
            return value
        
        return SLOT_PATTERN.sub(replace_slot, template)
    
    def _parse_hson(self, text: str):
        """Parse Hytale-like JSON (unquoted keys, relaxed syntax) into Python objects."""
        text = text.strip()
        if not text.startswith('[') or not text.endswith(']'):
            return []
        
        inner = text[1:-1].strip()
        if not inner:
            return []
            
        items = self._split_ignoring_nesting(inner, ',')
        parsed_list = []
        
        for item_str in items:
            item_str = item_str.strip()
            if item_str.startswith('{') and item_str.endswith('}'):
                parsed_list.append(self._parse_hson_object(item_str))
            else:
                pass 
                
        return parsed_list

    def _parse_hson_object(self, text: str) -> Dict[str, str]:
        text = text.strip()[1:-1]
        props = {}
        
        pairs = self._split_ignoring_nesting(text, ',')
        for pair in pairs:
            if ':' in pair:
                key, value = pair.split(':', 1)
                key = key.strip()
                value = value.strip()
                props[key] = value
        
        return props
    
    def _process_conditionals(self, content: str) -> str:
        def process_conditional(match):
            var_name = match.group(1)
            inner_content = match.group(2)
            if f"{{{{${var_name}}}}}" in content or f"{{{{${var_name}|" in content:
                return ""
            return inner_content
        
        return CONDITIONAL_PATTERN.sub(process_conditional, content)
    
    def _clean_unfilled_slots(self, content: str) -> str:
        def clean_slot(match):
            default_value = match.group(2)
            return default_value if default_value is not None else ""
        
        return SLOT_PATTERN.sub(clean_slot, content)


# ============================================================================
# CSS Loader
# ============================================================================

def load_all_css() -> str:
    """
    Load all CSS files from the styles directory.
    
    Priority order:
    1. If lotr-theme.bundle.css exists (compiled from modular sources), use it
    2. Otherwise fall back to individual CSS files
    
    This supports both the new modular CSS architecture (with compile_css.py)
    and the legacy single-file approach.
    """
    css_parts = []
    
    # Load base theme first (always needed)
    base_theme = STYLES_DIR / "base-theme.css"
    if base_theme.exists():
        css_parts.append(f"/* === base-theme.css === */\n{base_theme.read_text(encoding='utf-8')}")
    
    # Check for bundled CSS (compiled from modular sources)
    bundled_css = STYLES_DIR / "lotr-theme.bundle.css"
    lotr_theme = STYLES_DIR / "lotr-theme.css"
    
    if bundled_css.exists():
        # Use bundled CSS - this already contains tokens + all modules
        css_parts.append(f"/* === lotr-theme.bundle.css (compiled) === */\n{bundled_css.read_text(encoding='utf-8')}")
    elif lotr_theme.exists():
        # Fallback to single file (legacy or non-bundled setup)
        css_parts.append(f"/* === lotr-theme.css === */\n{lotr_theme.read_text(encoding='utf-8')}")
    
    # Load component styles
    components_css = COMPONENTS_DIR / "components.css"
    if components_css.exists():
        css_parts.append(f"/* === components.css === */\n{components_css.read_text(encoding='utf-8')}")
    
    return "\n\n".join(css_parts)


def get_browser_css_overrides() -> str:
    """
    Return CSS overrides to translate HyUI-specific properties to browser CSS.
    HyUI uses custom properties like layout-mode, anchor-* that need translation.
    """
    return """
/* ============================================================================
   BROWSER CSS OVERRIDES - Translate HyUI properties to browser CSS
   ============================================================================ */

* {
    box-sizing: border-box;
}

/* HyUI layout-mode translations */
[class*="c-container"], .c-panel, .page-overlay, div {
    display: flex;
    flex-direction: column;
}

[data-variant="flex-row"], .header-content, .panel-header, .action-buttons,
.footer, .navigation-buttons, .button-row, .header-ornament {
    flex-direction: row;
    align-items: center;
}

/* Gap and padding defaults */
.c-panel, .c-container {
    padding: 16px;
    gap: 12px;
}

/* Button base styling for browser */
.c-button, button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 8px 16px;
    cursor: pointer;
    border-radius: 4px;
    min-height: 40px;
    gap: 8px;
}

/* Label baseline */
.c-label, label, span {
    display: inline-block;
}

/* Image defaults */
.c-image, img {
    display: inline-block;
    object-fit: contain;
}

/* Progress bar */
.c-progress-bar {
    display: flex;
    height: 20px;
    background: var(--color-surface);
    border-radius: 4px;
    overflow: hidden;
}

.c-progress-bar .progress-fill {
    height: 100%;
    background: var(--color-primary);
    transition: width 0.3s ease;
}

/* Panel layouts */
.page-overlay {
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 20px;
}

.page-character-selection,
.page-character-creation,
.page-guild-management,
.page-marketplace,
.page-mount-system {
    width: 100%;
    max-width: 1200px;
    min-height: 600px;
    background: var(--color-surface);
    border: 2px solid var(--color-border);
    border-radius: 8px;
    padding: 24px;
}

/* Character list */
.character-list {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.character-list-container {
    flex: 1;
    overflow: auto;
}

/* Sidebar preview */
.sidebar-preview {
    min-width: 280px;
    max-width: 320px;
    background: var(--color-surface-elevated);
    border-left: 1px solid var(--color-border);
    padding: 16px;
}

/* Empty states */
.empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 48px;
    text-align: center;
    gap: 16px;
}

/* Footer */
.panel-footer, .footer {
    margin-top: auto;
    padding-top: 16px;
    border-top: 1px solid var(--color-border);
    display: flex;
    justify-content: space-between;
    align-items: center;
}

/* Error styling */
.error {
    color: var(--color-danger);
    background: rgba(204, 0, 0, 0.2);
    padding: 4px 8px;
    border-radius: 4px;
    font-size: 12px;
}

/* HUD specific */
.hud-container {
    position: relative;
    width: 100%;
    height: 100%;
}

.hud-quest-tracker, .hud-combat-frames {
    position: absolute;
    padding: 12px;
    background: rgba(0, 0, 0, 0.8);
    border: 1px solid var(--color-border);
    border-radius: 6px;
}

/* Widget containers */
.widget-character-entry,
.widget-quest-entry,
.widget-mount-card,
.widget-guild-member-entry {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px;
    background: var(--color-surface-elevated);
    border: 1px solid var(--color-border);
    border-radius: 6px;
}

.widget-character-entry:hover,
.widget-quest-entry:hover {
    border-color: var(--color-primary);
}

/* Portrait */
.c-portrait {
    width: 64px;
    height: 64px;
    border-radius: 50%;
    border: 2px solid var(--color-border);
    overflow: hidden;
}

/* Decorative elements */
.header-ornament {
    opacity: 0.6;
}

.header-title {
    flex: 1;
    text-align: center;
}

.header-subtitle {
    text-align: center;
    margin-top: 4px;
}
"""


# ============================================================================
# HTML Wrapper
# ============================================================================

def wrap_in_html(compiled_content: str, all_css: str, width: int, height: int, transparent: bool = False) -> str:
    """Wrap compiled HyUIML in a full HTML document for rendering."""
    bg_color = "transparent" if transparent else "#0a0a0a"
    browser_overrides = get_browser_css_overrides()
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HyUIML Preview</title>
    <style>
        /* Reset */
        *, *::before, *::after {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        html, body {{
            width: {width}px;
            height: {height}px;
            background-color: {bg_color};
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            overflow: hidden;
        }}
        
        /* HyUI Styles */
        {all_css}
        
        /* Browser Compatibility Overrides */
        {browser_overrides}
    </style>
</head>
<body>
    {compiled_content}
</body>
</html>
"""


# ============================================================================
# Component/Widget Wrapper (for individual component rendering)
# ============================================================================

def wrap_component_in_showcase(compiled_content: str, name: str, file_type: str) -> str:
    """Wrap a component/widget in a showcase container for better visibility."""
    return f"""
<div class="page-overlay" style="background: var(--color-background);">
    <div style="display: flex; flex-direction: column; align-items: center; gap: 24px; padding: 48px;">
        <div style="text-align: center;">
            <h2 style="color: var(--color-primary); font-size: 24px; margin-bottom: 8px;">{file_type}: {name}</h2>
            <p style="color: var(--color-text-muted); font-size: 14px;">Component Preview</p>
        </div>
        <div style="display: flex; gap: 24px; flex-wrap: wrap; justify-content: center; align-items: flex-start;">
            <div style="background: var(--color-surface); border: 1px solid var(--color-border); border-radius: 8px; padding: 24px;">
                {compiled_content}
            </div>
        </div>
    </div>
</div>
"""


# ============================================================================
# File Discovery
# ============================================================================

@dataclass
class HyUIMLFile:
    path: Path
    name: str
    file_type: str  # 'page', 'hud', 'widget', 'component'
    cache_status: CacheStatus = CacheStatus.MISSING_PNG
    cache_reason: str = ""
    
    @property
    def png_path(self) -> Path:
        return self.path.with_suffix('.png')
    
    @property
    def needs_render(self) -> bool:
        return self.cache_status != CacheStatus.UP_TO_DATE


def discover_files(pages_only: bool = False, cache: Optional[TemplateCache] = None, 
                   force: bool = False) -> List[HyUIMLFile]:
    """
    Discover all HyUIML files to render.
    If cache is provided, also checks cache status for each file.
    
    Supports the v1.5.0 page structure:
        pages/main-layout/**/*.hyuiml  -> 'page-main'
        pages/standalone/**/*.hyuiml   -> 'page-standalone'
        pages/*.hyuiml                 -> 'page' (legacy root pages)
        hud/**/*.hyuiml                -> 'hud'
        widgets/*.hyuiml               -> 'widget'
        components/*.hyuiml            -> 'component'
    
    Skips directories in SKIP_DIRECTORIES (e.g., _old, __pycache__).
    """
    results = []
    tracker = DependencyTracker(cache) if cache else None
    
    def should_skip_path(path: Path) -> bool:
        """Check if any parent directory should be skipped."""
        return any(part in SKIP_DIRECTORIES for part in path.parts)
    
    def add_file(file: Path, file_type: str):
        """Add a file to results with cache status check."""
        # Compute relative name for better identification
        try:
            rel_path = file.relative_to(VISUAL_DIR)
            display_name = str(rel_path.with_suffix('')).replace('\\', '/')
        except ValueError:
            display_name = file.stem
        
        hyuiml_file = HyUIMLFile(path=file, name=display_name, file_type=file_type)
        if tracker:
            status, reason = tracker.check_cache_status(hyuiml_file, force=force)
            hyuiml_file.cache_status = status
            hyuiml_file.cache_reason = reason
        results.append(hyuiml_file)
    
    # -------------------------------------------------------------------------
    # Pages: Recursive discovery from ALL subdirectories under pages/
    # -------------------------------------------------------------------------
    
    if PAGES_DIR.exists():
        for file in PAGES_DIR.rglob("*.hyuiml"):
            if not should_skip_path(file):
                # Determine page type based on path
                rel_path = file.relative_to(PAGES_DIR)
                if 'main-layout' in str(rel_path):
                    file_type = 'page-main'
                elif 'standalone' in str(rel_path):
                    file_type = 'page-standalone'
                else:
                    file_type = 'page'
                add_file(file, file_type)
    
    # -------------------------------------------------------------------------
    # HUD files: Support both root and nested
    # -------------------------------------------------------------------------
    if HUD_DIR.exists():
        for file in HUD_DIR.rglob("*.hyuiml"):
            if not should_skip_path(file):
                add_file(file, 'hud')
    
    # -------------------------------------------------------------------------
    # Widgets and Components (only if not pages_only)
    # -------------------------------------------------------------------------
    if not pages_only:
        if WIDGETS_DIR.exists():
            for file in WIDGETS_DIR.rglob("*.hyuiml"):
                if not should_skip_path(file):
                    add_file(file, 'widget')
        
        if COMPONENTS_DIR.exists():
            for file in COMPONENTS_DIR.rglob("*.hyuiml"):
                if not should_skip_path(file):
                    add_file(file, 'component')
    
    return results


# ============================================================================
# PNG Renderer
# ============================================================================

class PNGRenderer:
    """Renders HTML to PNG using Playwright."""
    
    def __init__(self, width: int = DEFAULT_WIDTH, height: int = DEFAULT_HEIGHT, 
                 scale: float = DEFAULT_SCALE, transparent: bool = False):
        self.width = width
        self.height = height
        self.scale = scale
        self.transparent = transparent
        self._browser = None
        self._playwright = None
    
    def __enter__(self):
        from playwright.sync_api import sync_playwright
        self._playwright = sync_playwright().start()
        self._browser = self._playwright.chromium.launch()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._browser:
            self._browser.close()
        if self._playwright:
            self._playwright.stop()
    
    def render(self, html_content: str, output_path: Path) -> bool:
        """Render HTML to PNG."""
        try:
            page = self._browser.new_page(
                viewport={'width': self.width, 'height': self.height},
                device_scale_factor=self.scale
            )
            
            page.set_content(html_content)
            
            # Wait for fonts and styles to load
            page.wait_for_load_state('networkidle')
            page.wait_for_timeout(100)  # Small delay for CSS rendering
            
            # Screenshot
            page.screenshot(
                path=str(output_path),
                full_page=False,
                omit_background=self.transparent
            )
            
            page.close()
            return True
        except Exception as e:
            print(f"  ✗ Render error: {e}")
            return False


# ============================================================================
# Main
# ============================================================================

def render_file(hyuiml_file: HyUIMLFile, cache: TemplateCache, compiler: HyUIMLCompiler,
                all_css: str, renderer: PNGRenderer, width: int, height: int, 
                transparent: bool) -> Tuple[bool, str]:
    """Render a single HyUIML file to PNG."""
    try:
        content = hyuiml_file.path.read_text(encoding='utf-8')
        
        # Compile template
        compiled = compiler.compile(content)
        
        # Wrap components/widgets in a showcase
        if hyuiml_file.file_type in ('component', 'widget'):
            compiled = wrap_component_in_showcase(compiled, hyuiml_file.name, hyuiml_file.file_type.title())
        
        # Wrap in full HTML
        html = wrap_in_html(compiled, all_css, width, height, transparent)
        
        # Render to PNG
        success = renderer.render(html, hyuiml_file.png_path)
        
        # Use the display name (relative path) for output
        display_name = hyuiml_file.name
        png_rel = hyuiml_file.png_path.name
        
        if success:
            return True, f"✓ {display_name} → {png_rel}"
        else:
            return False, f"✗ {display_name} - Render failed"
    
    except Exception as e:
        return False, f"✗ {hyuiml_file.name} - Error: {e}"


# ============================================================================
# Parallel Rendering Support
# ============================================================================

def _render_file_standalone(args: Tuple) -> Tuple[bool, str]:
    """
    Standalone render function for parallel processing.
    Each worker creates its own browser instance for isolation.
    """
    (file_path_str, file_name, file_type, png_path_str, 
     width, height, scale, transparent, all_css,
     components_dict, widgets_dict) = args
    
    from playwright.sync_api import sync_playwright
    
    file_path = Path(file_path_str)
    png_path = Path(png_path_str)
    
    try:
        # Rebuild cache from serialized dicts
        cache = TemplateCache.__new__(TemplateCache)
        cache.components = components_dict
        cache.widgets = widgets_dict
        
        compiler = HyUIMLCompiler(cache)
        
        # Read and compile content
        content = file_path.read_text(encoding='utf-8')
        compiled = compiler.compile(content)
        
        # Wrap components/widgets in a showcase
        if file_type in ('component', 'widget'):
            compiled = wrap_component_in_showcase(compiled, file_name, file_type.title())
        
        # Wrap in full HTML
        html = wrap_in_html(compiled, all_css, width, height, transparent)
        
        # Render using fresh browser context
        with sync_playwright() as p:
            browser = p.chromium.launch()
            try:
                page = browser.new_page(
                    viewport={'width': width, 'height': height},
                    device_scale_factor=scale
                )
                page.set_content(html)
                page.wait_for_load_state('networkidle')
                page.wait_for_timeout(100)
                page.screenshot(
                    path=str(png_path),
                    full_page=False,
                    omit_background=transparent
                )
                page.close()
            finally:
                browser.close()
        
        return True, f"✓ {file_type}/{file_name} → {png_path.name}"
    
    except Exception as e:
        return False, f"✗ {file_type}/{file_name} - Error: {e}"


def render_files_parallel(files: List[HyUIMLFile], cache: TemplateCache, 
                          all_css: str, width: int, height: int, 
                          scale: float, transparent: bool,
                          max_workers: Optional[int] = None) -> Tuple[int, int]:
    """
    Render multiple files in parallel using ProcessPoolExecutor.
    Returns (success_count, error_count).
    """
    if max_workers is None:
        # Use CPU count but cap at reasonable limit for browser instances
        max_workers = min(multiprocessing.cpu_count(), 8)
    
    # Serialize cache data for workers
    components_dict = cache.components
    widgets_dict = cache.widgets
    
    # Prepare work items
    work_items = [
        (
            str(f.path),
            f.name,
            f.file_type,
            str(f.png_path),
            width,
            height,
            scale,
            transparent,
            all_css,
            components_dict,
            widgets_dict
        )
        for f in files
    ]
    
    success_count = 0
    error_count = 0
    
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(_render_file_standalone, item): item for item in work_items}
        
        for future in as_completed(futures):
            success, message = future.result()
            print(f"  {message}")
            if success:
                success_count += 1
            else:
                error_count += 1
    
    return success_count, error_count


def main():
    parser = argparse.ArgumentParser(description="Render HyUIML templates to PNG images")
    parser.add_argument('--target', '-t', type=str, help="Render specific file by name (stem)")
    parser.add_argument('--pages-only', '-p', action='store_true', help="Only render pages and HUDs")
    parser.add_argument('--width', '-W', type=int, default=DEFAULT_WIDTH, help=f"Viewport width (default: {DEFAULT_WIDTH})")
    parser.add_argument('--height', '-H', type=int, default=DEFAULT_HEIGHT, help=f"Viewport height (default: {DEFAULT_HEIGHT})")
    parser.add_argument('--scale', '-s', type=float, default=DEFAULT_SCALE, help=f"Device scale factor (default: {DEFAULT_SCALE})")
    parser.add_argument('--transparent', action='store_true', help="Use transparent background")
    parser.add_argument('--dark-bg', action='store_true', help="Use dark background (default)")
    parser.add_argument('--parallel', '-j', type=int, nargs='?', const=0, default=None,
                        help="Enable parallel rendering. Optionally specify worker count (default: CPU count, max 8)")
    parser.add_argument('--sequential', action='store_true', help="Force sequential rendering (default when --parallel not specified)")
    parser.add_argument('--force', '-f', action='store_true', 
                        help="Force re-render all files, ignoring cache")
    parser.add_argument('--dry-run', '-n', action='store_true',
                        help="Preview what would be rendered without actually rendering")
    parser.add_argument('--verbose', '-v', action='store_true',
                        help="Show detailed cache status for all files")
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("HyUIML to PNG Renderer")
    print("=" * 60)
    
    # Load templates and CSS
    print("\n📚 Loading templates...")
    cache = TemplateCache()
    compiler = HyUIMLCompiler(cache)
    print(f"   Loaded {len(cache.components)} components, {len(cache.widgets)} widgets")
    
    print("\n🎨 Loading CSS styles...")
    all_css = load_all_css()
    
    # Discover files with cache status
    print("\n🔍 Discovering HyUIML files...")
    files = discover_files(pages_only=args.pages_only, cache=cache, force=args.force)
    
    # Filter by target if specified
    if args.target:
        files = [f for f in files if f.name == args.target or args.target in f.name]
        if not files:
            print(f"   ❌ No files found matching: {args.target}")
            sys.exit(1)
    
    print(f"   Found {len(files)} total files")
    
    # Separate files that need rendering from up-to-date ones
    files_to_render = [f for f in files if f.needs_render]
    files_up_to_date = [f for f in files if not f.needs_render]
    
    # Show verbose cache status if requested
    if args.verbose:
        print("\n📋 Cache status:")
        for f in files:
            status_icon = "🔄" if f.needs_render else "✅"
            print(f"   {status_icon} {f.name}: {f.cache_reason}")
    
    # Show summary
    print(f"\n📊 Cache analysis:")
    print(f"   ✅ Up-to-date: {len(files_up_to_date)} files (skipping)")
    print(f"   🔄 Need render: {len(files_to_render)} files")
    
    if files_up_to_date and not args.verbose:
        skipped_summary = {}
        for f in files_up_to_date:
            skipped_summary[f.file_type] = skipped_summary.get(f.file_type, 0) + 1
        skipped_parts = [f"{count} {ftype}s" for ftype, count in skipped_summary.items()]
        if skipped_parts:
            print(f"      Skipped: {', '.join(skipped_parts)}")
    
    # Handle dry-run mode
    if args.dry_run:
        print("\n🔍 DRY RUN - would render:")
        if files_to_render:
            for f in files_to_render:
                print(f"   📄 {f.name} ({f.cache_reason})")
        else:
            print("   (nothing to render, all files up to date)")
        print("\n✅ Dry run complete. Use without --dry-run to actually render.")
        return
    
    # Check for playwright (only needed when actually rendering)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("\n❌ Playwright not installed!")
        print("   Run: pip install playwright && playwright install chromium")
        sys.exit(1)
    
    # Nothing to render?
    if not files_to_render:
        print("\n✅ All files are up to date! Nothing to render.")
        print("   Use --force to re-render all files.")
        return
    
    # Determine rendering mode
    use_parallel = args.parallel is not None and not args.sequential
    max_workers = args.parallel if args.parallel and args.parallel > 0 else None
    
    if use_parallel:
        worker_count = max_workers or min(multiprocessing.cpu_count(), 8)
        print(f"\n📸 Rendering to PNG ({args.width}x{args.height} @ {args.scale}x) [PARALLEL: {worker_count} workers]...")
    else:
        print(f"\n📸 Rendering to PNG ({args.width}x{args.height} @ {args.scale}x) [SEQUENTIAL]...")
    print("-" * 60)
    
    import time
    start_time = time.perf_counter()
    
    if use_parallel and len(files_to_render) > 1:
        # Parallel rendering with multiple processes
        success_count, error_count = render_files_parallel(
            files_to_render, cache, all_css,
            args.width, args.height, args.scale, args.transparent,
            max_workers=max_workers
        )
    else:
        # Sequential rendering (original behavior)
        success_count = 0
        error_count = 0
        
        with PNGRenderer(
            width=args.width, 
            height=args.height, 
            scale=args.scale,
            transparent=args.transparent
        ) as renderer:
            for hyuiml_file in files_to_render:
                success, message = render_file(
                    hyuiml_file, cache, compiler, all_css, renderer,
                    args.width, args.height, args.transparent
                )
                print(f"  {message}")
                if success:
                    success_count += 1
                else:
                    error_count += 1
    
    elapsed_time = time.perf_counter() - start_time
    
    # Summary
    print("-" * 60)
    print(f"\n✅ Rendered: {success_count}/{len(files_to_render)} files in {elapsed_time:.2f}s")
    if len(files_to_render) > 0:
        print(f"   Average: {elapsed_time/len(files_to_render):.2f}s per file")
    if len(files_up_to_date) > 0:
        print(f"   Skipped: {len(files_up_to_date)} up-to-date files")
    if error_count > 0:
        print(f"❌ Errors: {error_count}")
    
    print("\nPNG files saved alongside .hyuiml files:")
    for f in files_to_render:
        if f.png_path.exists():
            print(f"  📷 {f.png_path.relative_to(VISUAL_DIR)}")


if __name__ == "__main__":
    main()

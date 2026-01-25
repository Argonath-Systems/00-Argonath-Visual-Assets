#!/usr/bin/env python3
"""
HyUI Validator
Validates .hyuiml and .css files against adherence to the HyUI specification.
"""

import os
import re
import sys
from pathlib import Path
from html.parser import HTMLParser
from typing import List, Dict, Set, Tuple

# ============================================================================
# Configuration
# ============================================================================

PROJECT_ROOT = Path(__file__).parents[3]
BASELINE_DOC = PROJECT_ROOT / "HyUI" / "docs" / "elements.md" # Validating based on HyUI/docs
IMPL_DIR = PROJECT_ROOT / "HyUI" / "implementations"
# Fallback to hyuiml.md if elements.md is limited
BASELINE_HYUIML = PROJECT_ROOT / "docs" / "_how-to" / "hyui" / "hyuiml.md"

# ============================================================================
# HyUI Specification Definitions
# ============================================================================

ALLOWED_TAGS = {
    "div", "button", "img", "label", "input", "progress", 
    "select", "option", "span", "p", "a", "nav", "section", "header", "footer",
    "style" # Explicitly allowed per elements.md example
}

ALLOWED_ATTRIBUTES = {
    "id", "class", "style", "src", "href", "value", "type", "max", "min", "placeholder",
    "data-variant", "data-size", "data-style", "data-color", "data-weight",
    "data-state", "data-tabs", "data-selected", "data-type", "data-zoom",
    "data-offset-x", "data-offset-y",
    # HyUI specific data attributes
    "data-hyui-showlabel", "data-hyui-item-id"
}

# CSS Properties known to be supported by HyUI's parser (TagHandler.java + docs)
ALLOWED_CSS_PROPERTIES = {
    # Layout
    "layout-mode", "gap", "row-gap", "column-gap", "flex-weight", "flex-direction",
    "justify-content", "align-items", "overflow", "overflow-y", "overflow-x",
    
    # Anchors
    "anchor-left", "anchor-right", "anchor-top", "anchor-bottom",
    "anchor-width", "anchor-height", "anchor-min-width", "anchor-max-width",
    "anchor-min-height", "anchor-max-height",
    
    # Spacing
    "padding", "padding-left", "padding-right", "padding-top", "padding-bottom",
    "margin", "margin-left", "margin-right", "margin-top", "margin-bottom",
    
    # Visuals
    "background-color", "background", "color", "opacity", "visibility",
    "border", "border-color", "border-width", "border-style", 
    "border-radius", "border-top", "border-bottom", "border-left", "border-right",
    
    # Text
    "font-size", "font-weight", "font-family", "text-align", "line-height",
    "letter-spacing", "text-transform", "white-space",
    
    # HyUI Specifics (from doc/element-validation.md)
    "hyui-entry-label-style", "hyui-selected-entry-label-style", "hyui-popup-style",
    "alignment", "horizontal-alignment", "vertical-alignment", # Explicitly listed in docs
    "outline-color", "letter-spacing", "wrap",
    
    # Standard CSS allowed for browser polyfills (but maybe ignored by HyUI)
    "display", "position", "top", "left", "right", "bottom", "width", "height",
    "min-width", "max-width", "min-height", "max-height", "z-index",
    "cursor", "transition", "transform", "pointer-events", "list-style"
}

# Values for specific properties
ENUM_VALUES = {
    "layout-mode": {
        "top", "bottom", "left", "right", "center", "middle", 
        "topscrolling", "bottomscrolling", "centermiddle", 
        "leftcenterwrap", "rightcenterwrap", "full",
        "top-scrolling", "bottom-scrolling", "center-middle" # Variations seen
    }
}

# ============================================================================
# Validator Logic
# ============================================================================

class HyUIMLValidator(HTMLParser):
    """
    Validates HyUIML content against baseline and experimental definitions.
    Baseline: Defined in hyuiml.md
    Experimental: Defined in HyUI/implementations/*.java
    """
    def __init__(self):
        super().__init__()
        self.allowed_tags: Set[str] = set(ALLOWED_TAGS)
        self.allowed_attrs: Set[str] = set(ALLOWED_ATTRIBUTES)
        self.experimental_tags: Set[str] = set()
        self.experimental_attrs: Set[str] = set()
        self.current_report: 'ValidationReport' = None
        self.current_file: Path = None
        
        self._load_baseline()
        self._load_experimental()

    def _load_baseline(self):
        """Load allowed tags/attrs from hyuiml.md (augmenting hardcoded list)"""
        # Load from hyuiml.md for missing definitions
        if BASELINE_HYUIML.exists():
            try:
                content = BASELINE_HYUIML.read_text(encoding='utf-8')
                lines = content.splitlines()
                
                # Parse Tags from table
                in_table = False
                for line in lines:
                    if "| HTML Tag" in line:
                        in_table = True
                        continue
                    if in_table and line.strip().startswith("|"):
                        parts = line.split("|")
                        if len(parts) > 1:
                            raw_tag = parts[1].strip()
                            clean_tag = raw_tag.replace('`', '').replace('<', '').replace('>', '').strip()
                            tag_name = clean_tag.split()[0] 
                            if tag_name:
                                self.allowed_tags.add(tag_name)
                    elif in_table and not line.strip().startswith("|") and line.strip():
                        in_table = False
                
                # Parse Attributes list
                in_attrs = False 
                for line in lines:
                    if "#### Attributes" in line:
                        in_attrs = True
                        continue
                    if in_attrs and line.strip().startswith("*"):
                        match = re.search(r'\*\s+`([\w-]+)`', line)
                        if match:
                            self.allowed_attrs.add(match.group(1))
                    elif in_attrs and line.startswith("#"):
                        in_attrs = False
                        
                # Explicit known exceptions and common HTML/HyUI extensions
                self.allowed_tags.update([
                    'ui-hud', 'ui-page', 'style', 'script', 
                    'page', 'hud', 'modal', 'itemicon', 'textarea'
                ])
                self.allowed_attrs.update([
                    'anchor', 'offset-x', 'offset-y', 'modal', 
                    'height', 'width', 'title', 'alt', 'step', 'rows', 'cols', 'for',
                    'item', 'modal-closeable', 'modal-close'
                ])
                
                # Add commonly used CSS properties seen in themes/layouts
                global ALLOWED_CSS_PROPERTIES
                ALLOWED_CSS_PROPERTIES.update([
                    'horizontal-align', 'align', 'filter', 'backdrop-filter', 
                    'box-shadow', 'background-image', 'background-size', 'background-repeat', 
                    'content', 'animation', 'scrollbar-width', 'scrollbar-color', 'text-decoration',
                    'border-bottom-color', 'border-left-color', 'border-right-color', 'border-top-color'
                ])

            except Exception as e:
                print(f"Warning: Failed to load baseline hyuiml: {e}")

    def _load_experimental(self):
        """Load experimental tags/attrs from HyUI implementations."""
        if not IMPL_DIR.exists():
            return
            
        for file in IMPL_DIR.glob("*"):
            if file.is_dir(): continue
            try:
                content = file.read_text(encoding='utf-8')
                
                # 1. Java Tag Definition
                self.experimental_tags.update(re.findall(r'tagName\(\)\.equalsIgnoreCase\("([\w-]+)"\)', content))
                
                # 2. Java Attribute Definition
                self.experimental_attrs.update(re.findall(r'case "([\w-]+)":', content))
                self.experimental_attrs.update(re.findall(r'\.attr\("([\w-]+)"\)', content))
                self.experimental_attrs.update(re.findall(r'\.getAttribute\("([\w-]+)"\)', content))
                
                # 3. Usage Examples
                found_tags = re.findall(r'<([a-z][\w-]+)(?:\s|>)', content)
                for tag in found_tags:
                     if tag not in self.allowed_tags:
                         self.experimental_tags.add(tag)

                found_attrs = re.findall(r'\s(data-[\w-]+)=', content)
                self.experimental_attrs.update(found_attrs)
                
            except Exception as e:
                print(f"Warning: Failed to read implementation file {file}: {e}")

    def validate_file(self, file_path: Path, report: 'ValidationReport'):
        """Run validation on a file."""
        self.current_report = report
        self.current_file = file_path
        self.reset()
        
        try:
            content = file_path.read_text(encoding='utf-8')
            # Remove manifest header before parsing if present
            content = re.sub(r'<!--@manifest\s*(.*?)-->', '', content, flags=re.DOTALL)
            self.feed(content)
        except Exception as e:
            report.error(file_path, 0, f"HTML Parsing Error: {e}")

    def handle_starttag(self, tag, attrs):
        if tag not in self.allowed_tags:
            if tag in self.experimental_tags:
                 self.current_report.warning(self.current_file, self.getpos()[0], f"EXPERIMENTAL: Tag <{tag}>")
            else:
                 self.current_report.error(self.current_file, self.getpos()[0], f"Invalid Tag: <{tag}>")
        
        for attr, val in attrs:
            # Ignore template syntax (Handlebars/Mustache) and operators
            if any(attr.startswith(p) for p in ["data-", "{{", "$", "!", "if", "}"]):
                continue
            if attr in ["<", ">", "<=", ">=", "&&", "||"]:
                continue

            if attr not in self.allowed_attrs:
                if attr in self.experimental_attrs:
                     self.current_report.warning(self.current_file, self.getpos()[0], f"EXPERIMENTAL: Attribute '{attr}' on <{tag}>")
                else:
                     self.current_report.error(self.current_file, self.getpos()[0], f"Invalid Attribute: '{attr}' on <{tag}>")


class ValidationReport:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.files_checked = 0

    def error(self, file_path: Path, line: int, message: str):
        self.errors.append(f"ERROR: {file_path.name}:{line} - {message}")

    def warning(self, file_path: Path, line: int, message: str):
        self.warnings.append(f"WARN:  {file_path.name}:{line} - {message}")

    def print_summary(self):
        print(f"\nLocked validation report for {self.files_checked} files:")
        if not self.errors and not self.warnings:
            print("✅ No issues found.")
            return

        for w in self.warnings:
            print(w)
        for e in self.errors:
            print(e)
        
        print(f"\nSummary: {len(self.errors)} errors, {len(self.warnings)} warnings.")

def validate_css_content(content: str, file_path: Path, report: ValidationReport, start_line_offset: int = 0):
    lines = content.split('\n')
    in_comment = False
    
    # Regex to find "property: value;"
    prop_pattern = re.compile(r'^\s*([a-zA-Z0-9-]+)\s*:\s*(.+?)(?:;|\s*$)+(.*)')
    
    for i, line in enumerate(lines):
        line_num = start_line_offset + i + 1
        stripped = line.strip()
        
        # Simple comment handling (multiline C-style)
        if '/*' in stripped:
            if '*/' in stripped:
                stripped = re.sub(r'/\*.*?\*/', '', stripped) # Inline comment removed
            else:
                in_comment = True
                continue
        if in_comment:
            if '*/' in stripped:
                in_comment = False
                stripped = stripped.split('*/', 1)[1]
            else:
                continue
                
        # Skip empty lines, brace lines, selector lines (roughly)
        if not stripped or stripped.startswith(('}', '{', '@', '/*', '*')):
            continue
        if '{' in stripped and not ':' in stripped.split('{')[0]: # likely a selector
            continue
            
        match = prop_pattern.match(stripped)
        if match:
            prop = match.group(1).lower()
            val = match.group(2).strip()
            
            # 1. Validate Property Name
            if prop not in ALLOWED_CSS_PROPERTIES and not prop.startswith('--'):
                report.error(file_path, line_num, f"Unknown CSS property '{prop}'")
                
            # 2. Validate Enum Values
            if prop in ENUM_VALUES:
                norm_val = val.lower().replace("'", "").replace('"', "")
                # Handle variables or complex values roughly
                if not norm_val.startswith(('var(', '$')) and norm_val not in ENUM_VALUES[prop]:
                     report.error(file_path, line_num, f"Invalid value '{val}' for property '{prop}'. Expected one of: {ENUM_VALUES[prop]}")

def validate_hyuiml_file(file_path: Path, report: ValidationReport, validator: HyUIMLValidator):
    # 1. Validate Tags & Attributes using HyUIMLValidator (Strict + Experimental support)
    validator.validate_file(file_path, report)

    # 2. Validate Inline CSS & Style Blocks (Regex based, keeping existing logic for CSS)
    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception:
        return # Handled by validator

    # Check inline styles
    for i, line in enumerate(content.split('\n')):
        line_num = i + 1
        style_match = re.search(r'style="([^"]+)"', line)
        if style_match:
            style_content = style_match.group(1)
            # Validate inline CSS style content
            props = [p.strip() for p in style_content.split(';') if p.strip()]
            for p in props:
                if ':' in p:
                    k, v = p.split(':', 1)
                    k = k.strip().lower()
                    v = v.strip()
                    if k not in ALLOWED_CSS_PROPERTIES:
                         report.error(file_path, line_num, f"Unknown inline CSS property '{k}'")
                    if k in ENUM_VALUES:
                        if v.lower() not in ENUM_VALUES[k] and not v.startswith(('$', '{', 'var(')):
                            report.error(file_path, line_num, f"Invalid inline value '{v}' for '{k}'.")

    # Separately validate style blocks content
    style_blocks = re.finditer(r'<style>(.*?)</style>', content, re.DOTALL)
    for match in style_blocks:
        style_content = match.group(1)
        # simplistic line offset calculation
        start_offset = content[:match.start()].count('\n') + 1
        validate_css_content(style_content, file_path, report, start_offset)


def validate_css_file(file_path: Path, report: ValidationReport):
    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception as e:
        report.error(file_path, 0, f"Could not read file: {e}")
        return
        
    validate_css_content(content, file_path, report)

def main():
    root_dir = Path(".")
    report = ValidationReport()
    validator = HyUIMLValidator()
    
    # 1. Scan .hyuiml files
    for path in root_dir.rglob("*.hyuiml"):
        if "_old" in str(path): continue
        report.files_checked += 1
        validate_hyuiml_file(path, report, validator)
        
    # 2. Scan .css files
    for path in root_dir.rglob("*.css"):
        if "_old" in str(path): continue
        report.files_checked += 1
        validate_css_file(path, report) # Pass full path object

    report.print_summary()

if __name__ == "__main__":
    main()

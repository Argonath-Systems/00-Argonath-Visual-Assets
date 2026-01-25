#!/usr/bin/env python3
"""
AI Agent Render Loop

Enables AI agents (Claude, Gemini, etc.) to render HyUIML files, 
inspect the output visually, and iterate on improvements.

This script is designed to be called by AI agents during their workflow:
1. AI writes/modifies a .hyuiml file
2. AI calls this script to render and get feedback
3. Script returns structured output + base64 image for vision analysis
4. AI critiques the result and iterates

Usage:
    python ai_render_loop.py render <file>              # Render and output for AI inspection
    python ai_render_loop.py validate <file>            # Validate only, structured output
    python ai_render_loop.py check <file>               # Full check: validate + render + critique prompts
    python ai_render_loop.py compare <file> --golden    # Compare against golden reference
    python ai_render_loop.py batch <dir>                # Process all files in directory

Output Modes:
    --json          Output structured JSON (default for AI consumption)
    --base64        Include base64-encoded PNG for vision models
    --critique      Include self-critique checklist prompts
    --verbose       Detailed logging

Examples:
    # AI agent typical workflow:
    python ai_render_loop.py check pages/inventory.hyuiml --base64 --critique
    
    # Quick validation before render:
    python ai_render_loop.py validate pages/inventory.hyuiml --json
"""

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field, asdict
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional, Any
from enum import Enum

# ============================================================================
# Configuration
# ============================================================================

SCRIPT_DIR = Path(__file__).parent.resolve()
VISUAL_DIR = SCRIPT_DIR
PAGES_DIR = VISUAL_DIR / "pages"
HUD_DIR = VISUAL_DIR / "hud"
COMPONENTS_DIR = VISUAL_DIR / "components"
WIDGETS_DIR = VISUAL_DIR / "widgets"
GOLDEN_DIR = VISUAL_DIR / "golden"
STYLES_DIR = VISUAL_DIR / "styles"

# Ensure golden directory exists
GOLDEN_DIR.mkdir(exist_ok=True)

# ============================================================================
# Data Structures
# ============================================================================

class Severity(str, Enum):
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"
    SUCCESS = "success"

@dataclass
class ValidationIssue:
    severity: str
    code: str
    message: str
    line: Optional[int] = None
    column: Optional[int] = None
    suggestion: Optional[str] = None

@dataclass
class RenderResult:
    success: bool
    png_path: Optional[str] = None
    png_base64: Optional[str] = None
    width: Optional[int] = None
    height: Optional[int] = None
    render_time_ms: Optional[int] = None
    error: Optional[str] = None

@dataclass 
class CritiquePrompt:
    category: str
    question: str
    guidance: str

@dataclass
class AIFeedback:
    file_path: str
    timestamp: str
    validation: Dict[str, Any]
    render: Optional[RenderResult]
    critique_prompts: List[CritiquePrompt]
    golden_comparison: Optional[Dict[str, Any]] = None
    
    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2, default=str)

# ============================================================================
# Critique Prompts for AI Self-Evaluation
# ============================================================================

CRITIQUE_PROMPTS = [
    CritiquePrompt(
        category="Layout",
        question="Is the layout balanced and visually hierarchical?",
        guidance="Check: proper spacing, alignment, visual weight distribution, clear content grouping"
    ),
    CritiquePrompt(
        category="Typography", 
        question="Is text readable and appropriately sized?",
        guidance="Check: font sizes (min 12px for body), contrast ratios, heading hierarchy, line spacing"
    ),
    CritiquePrompt(
        category="Theme Compliance",
        question="Does this match the LOTR/High Fantasy theme?",
        guidance="Check: dark backgrounds (#1a1a26), earthy accents, medieval UI patterns, no modern/flat UI"
    ),
    CritiquePrompt(
        category="Interactivity",
        question="Are interactive elements clearly identifiable?",
        guidance="Check: buttons have hover states, clickable areas are obvious, focus indicators present"
    ),
    CritiquePrompt(
        category="Completeness",
        question="Does the UI fulfill its functional requirements?",
        guidance="Check: all specified features present, no placeholder content, proper data bindings"
    ),
    CritiquePrompt(
        category="HyUI Compliance",
        question="Does the markup use only valid HyUI elements and properties?",
        guidance="Check: no generic HTML, proper data-hyui-* attributes, valid CSS properties"
    ),
    CritiquePrompt(
        category="Responsiveness",
        question="Will this scale properly with ui-scale?",
        guidance="Check: anchor-* sizing, flexible layouts, no hardcoded pixel values that break scaling"
    ),
    CritiquePrompt(
        category="Polish",
        question="What specific improvements would elevate this UI?",
        guidance="Identify: spacing tweaks, color adjustments, missing visual feedback, accessibility gaps"
    ),
]

# ============================================================================
# Validation Engine
# ============================================================================

class HyUIValidator:
    """Validates HyUIML files against the HyUI specification."""
    
    # Allowed HyUI elements
    ALLOWED_TAGS = {
        "div", "button", "img", "label", "input", "progress",
        "select", "option", "span", "p", "a", "nav", "section", 
        "header", "footer", "style", "sprite", "modal",
        "ui-page", "ui-hud"
    }
    
    # Allowed CSS properties (HyUI-specific + subset of standard)
    ALLOWED_CSS = {
        "layout-mode", "gap", "row-gap", "column-gap", "flex-weight",
        "anchor-left", "anchor-right", "anchor-top", "anchor-bottom",
        "anchor-width", "anchor-height", "anchor-min-width", "anchor-max-width",
        "anchor-min-height", "anchor-max-height",
        "padding", "padding-left", "padding-right", "padding-top", "padding-bottom",
        "margin", "margin-left", "margin-right", "margin-top", "margin-bottom",
        "background-color", "background", "color", "opacity", "visibility",
        "border", "border-color", "border-width", "border-radius",
        "font-size", "font-weight", "text-align", "text-transform",
        "hyui-style-reference", "ui-scale", "scale",
        "width", "height", "min-width", "max-width", "min-height", "max-height",
        "display", "position", "top", "left", "right", "bottom", "z-index",
        "horizontal-align", "vertical-align", "alignment",
        "start-color", "end-color", "outline-color"
    }
    
    def __init__(self):
        self.issues: List[ValidationIssue] = []
    
    def validate_file(self, file_path: Path) -> Dict[str, Any]:
        """Validate a HyUIML file and return structured results."""
        self.issues = []
        
        if not file_path.exists():
            return {
                "valid": False,
                "errors": 1,
                "warnings": 0,
                "issues": [asdict(ValidationIssue(
                    severity="error",
                    code="FILE_NOT_FOUND",
                    message=f"File not found: {file_path}"
                ))]
            }
        
        content = file_path.read_text(encoding='utf-8')
        lines = content.splitlines()
        
        # Run validation checks
        self._check_tags(content, lines)
        self._check_css_properties(content, lines)
        self._check_template_syntax(content, lines)
        self._check_ids(content, lines)
        self._check_structure(content, lines)
        
        errors = sum(1 for i in self.issues if i.severity == "error")
        warnings = sum(1 for i in self.issues if i.severity == "warning")
        
        return {
            "valid": errors == 0,
            "errors": errors,
            "warnings": warnings,
            "issues": [asdict(i) for i in self.issues]
        }
    
    def _check_tags(self, content: str, lines: List[str]):
        """Check for invalid HTML tags."""
        tag_pattern = re.compile(r'<(\w+)[\s>]')
        for i, line in enumerate(lines, 1):
            for match in tag_pattern.finditer(line):
                tag = match.group(1).lower()
                if tag not in self.ALLOWED_TAGS and not tag.startswith('!'):
                    self.issues.append(ValidationIssue(
                        severity="error",
                        code="INVALID_TAG",
                        message=f"Invalid HyUI tag: <{tag}>",
                        line=i,
                        suggestion=f"Use an allowed tag: {', '.join(sorted(self.ALLOWED_TAGS)[:5])}..."
                    ))
    
    def _check_css_properties(self, content: str, lines: List[str]):
        """Check for invalid CSS properties."""
        # Check inline styles
        style_pattern = re.compile(r'style="([^"]*)"')
        prop_pattern = re.compile(r'([\w-]+)\s*:')
        
        for i, line in enumerate(lines, 1):
            for style_match in style_pattern.finditer(line):
                style_content = style_match.group(1)
                for prop_match in prop_pattern.finditer(style_content):
                    prop = prop_match.group(1).lower()
                    if prop not in self.ALLOWED_CSS:
                        self.issues.append(ValidationIssue(
                            severity="warning",
                            code="UNKNOWN_CSS_PROPERTY",
                            message=f"Unknown CSS property: {prop}",
                            line=i,
                            suggestion="Check HyUI docs for supported properties"
                        ))
    
    def _check_template_syntax(self, content: str, lines: List[str]):
        """Check template syntax validity."""
        # Check for unclosed template tags
        opens = len(re.findall(r'\{\{#(if|each)', content))
        closes = len(re.findall(r'\{\{/(if|each)\}\}', content))
        
        if opens != closes:
            self.issues.append(ValidationIssue(
                severity="error",
                code="UNCLOSED_TEMPLATE",
                message=f"Unclosed template blocks: {opens} opens, {closes} closes"
            ))
        
        # Check component references
        component_pattern = re.compile(r'\{\{@component/([^:}]+)')
        for match in component_pattern.finditer(content):
            comp_name = match.group(1)
            comp_file = COMPONENTS_DIR / f"{comp_name}.hyuiml"
            if not comp_file.exists():
                self.issues.append(ValidationIssue(
                    severity="error",
                    code="MISSING_COMPONENT",
                    message=f"Referenced component not found: {comp_name}",
                    suggestion=f"Create {comp_file} or check spelling"
                ))
        
        # Check widget references
        widget_pattern = re.compile(r'\{\{@widget/([^:}]+)')
        for match in widget_pattern.finditer(content):
            widget_name = match.group(1)
            widget_file = WIDGETS_DIR / f"{widget_name}.hyuiml"
            if not widget_file.exists():
                self.issues.append(ValidationIssue(
                    severity="error",
                    code="MISSING_WIDGET", 
                    message=f"Referenced widget not found: {widget_name}",
                    suggestion=f"Create {widget_file} or check spelling"
                ))
    
    def _check_ids(self, content: str, lines: List[str]):
        """Check for duplicate IDs."""
        id_pattern = re.compile(r'id="([^"]+)"')
        ids_found: Dict[str, int] = {}
        
        for i, line in enumerate(lines, 1):
            for match in id_pattern.finditer(line):
                id_val = match.group(1)
                if id_val in ids_found:
                    self.issues.append(ValidationIssue(
                        severity="error",
                        code="DUPLICATE_ID",
                        message=f"Duplicate ID: '{id_val}' (first at line {ids_found[id_val]})",
                        line=i
                    ))
                else:
                    ids_found[id_val] = i
    
    def _check_structure(self, content: str, lines: List[str]):
        """Check overall structure requirements."""
        # Check for container class on main div
        if 'class="container"' not in content and '<div class="container' not in content:
            has_main_container = re.search(r'<div[^>]*class="[^"]*container[^"]*"', content)
            if not has_main_container and '<ui-page' not in content and '<ui-hud' not in content:
                self.issues.append(ValidationIssue(
                    severity="info",
                    code="MISSING_CONTAINER",
                    message="Consider wrapping content in a container class for consistent styling"
                ))

# ============================================================================
# Render Engine
# ============================================================================

def render_file(file_path: Path, include_base64: bool = False) -> RenderResult:
    """Render a HyUIML file to PNG using the existing render script."""
    import time
    start_time = time.time()
    
    # Determine output PNG path
    png_path = file_path.with_suffix('.png')
    
    try:
        # Call the render script
        result = subprocess.run(
            [sys.executable, str(VISUAL_DIR / "render_hyuiml_to_png.py"),
             "--target", file_path.stem,
             "--force"],
            cwd=str(VISUAL_DIR),
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode != 0:
            return RenderResult(
                success=False,
                error=f"Render failed: {result.stderr or result.stdout}"
            )
        
        # Check if PNG was created
        if not png_path.exists():
            # Try alternate locations based on file type
            if "pages" in str(file_path):
                png_path = file_path.with_suffix('.png')
            elif "hud" in str(file_path):
                png_path = file_path.with_suffix('.png')
            
            if not png_path.exists():
                return RenderResult(
                    success=False,
                    error=f"PNG not found at expected path: {png_path}"
                )
        
        render_time = int((time.time() - start_time) * 1000)
        
        # Get image dimensions
        width, height = None, None
        try:
            from PIL import Image
            with Image.open(png_path) as img:
                width, height = img.size
        except ImportError:
            pass  # PIL not available, skip dimensions
        
        # Encode to base64 if requested
        png_base64 = None
        if include_base64:
            with open(png_path, 'rb') as f:
                png_base64 = base64.b64encode(f.read()).decode('utf-8')
        
        return RenderResult(
            success=True,
            png_path=str(png_path),
            png_base64=png_base64,
            width=width,
            height=height,
            render_time_ms=render_time
        )
        
    except subprocess.TimeoutExpired:
        return RenderResult(
            success=False,
            error="Render timed out after 60 seconds"
        )
    except Exception as e:
        return RenderResult(
            success=False,
            error=f"Render error: {str(e)}"
        )

# ============================================================================
# Golden Reference Comparison
# ============================================================================

def compare_to_golden(file_path: Path, png_path: Path) -> Optional[Dict[str, Any]]:
    """Compare rendered PNG to golden reference if it exists."""
    golden_name = file_path.stem + ".golden.png"
    golden_path = GOLDEN_DIR / golden_name
    
    if not golden_path.exists():
        return {
            "has_golden": False,
            "message": f"No golden reference found. Create with: cp {png_path} {golden_path}"
        }
    
    try:
        from PIL import Image
        import imagehash
        
        golden_img = Image.open(golden_path)
        current_img = Image.open(png_path)
        
        # Perceptual hash comparison
        golden_hash = imagehash.phash(golden_img)
        current_hash = imagehash.phash(current_img)
        hash_diff = golden_hash - current_hash
        
        # Size comparison
        size_match = golden_img.size == current_img.size
        
        # Pixel diff (if same size)
        pixel_diff_percent = None
        if size_match:
            from PIL import ImageChops
            diff = ImageChops.difference(golden_img.convert('RGB'), current_img.convert('RGB'))
            diff_pixels = sum(diff.convert('L').point(lambda x: 1 if x > 10 else 0).getdata())
            total_pixels = golden_img.width * golden_img.height
            pixel_diff_percent = round((diff_pixels / total_pixels) * 100, 2)
        
        return {
            "has_golden": True,
            "golden_path": str(golden_path),
            "hash_distance": hash_diff,
            "size_match": size_match,
            "pixel_diff_percent": pixel_diff_percent,
            "similar": hash_diff < 10  # Threshold for "similar enough"
        }
        
    except ImportError:
        return {
            "has_golden": True,
            "golden_path": str(golden_path),
            "error": "Install PIL and imagehash for comparison: pip install Pillow imagehash"
        }
    except Exception as e:
        return {
            "has_golden": True,
            "error": str(e)
        }

# ============================================================================
# Main AI Feedback Generator
# ============================================================================

def generate_ai_feedback(
    file_path: Path,
    do_render: bool = True,
    include_base64: bool = False,
    include_critique: bool = True,
    compare_golden: bool = False
) -> AIFeedback:
    """Generate comprehensive feedback for AI agent consumption."""
    
    # Validate
    validator = HyUIValidator()
    validation_result = validator.validate_file(file_path)
    
    # Render (if requested and validation passed or forced)
    render_result = None
    if do_render:
        render_result = render_file(file_path, include_base64=include_base64)
    
    # Golden comparison
    golden_result = None
    if compare_golden and render_result and render_result.success:
        golden_result = compare_to_golden(file_path, Path(render_result.png_path))
    
    # Critique prompts (if requested)
    critique_prompts = CRITIQUE_PROMPTS if include_critique else []
    
    return AIFeedback(
        file_path=str(file_path),
        timestamp=datetime.now().isoformat(),
        validation=validation_result,
        render=asdict(render_result) if render_result else None,
        critique_prompts=[asdict(p) for p in critique_prompts],
        golden_comparison=golden_result
    )

# ============================================================================
# CLI Interface
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="AI Agent Render Loop - HyUIML visual feedback for AI iteration",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python ai_render_loop.py check pages/inventory.hyuiml --base64 --critique
  python ai_render_loop.py validate pages/inventory.hyuiml
  python ai_render_loop.py render pages/inventory.hyuiml --base64
        """
    )
    
    parser.add_argument("command", choices=["render", "validate", "check", "compare", "batch"],
                        help="Command to execute")
    parser.add_argument("target", nargs="?", help="File or directory to process")
    parser.add_argument("--json", action="store_true", default=True, 
                        help="Output as JSON (default)")
    parser.add_argument("--base64", action="store_true",
                        help="Include base64-encoded PNG for vision models")
    parser.add_argument("--critique", action="store_true",
                        help="Include self-critique checklist prompts")
    parser.add_argument("--golden", action="store_true",
                        help="Compare against golden reference")
    parser.add_argument("--verbose", action="store_true",
                        help="Verbose output")
    
    args = parser.parse_args()
    
    if not args.target:
        parser.error("Target file or directory required")
    
    target_path = Path(args.target)
    
    # If relative path, try to resolve against known directories
    if not target_path.is_absolute():
        for base_dir in [VISUAL_DIR, PAGES_DIR, HUD_DIR, COMPONENTS_DIR, WIDGETS_DIR]:
            candidate = base_dir / args.target
            if candidate.exists():
                target_path = candidate
                break
            # Try with .hyuiml extension
            candidate_ext = base_dir / (args.target + ".hyuiml")
            if candidate_ext.exists():
                target_path = candidate_ext
                break
    
    if args.command == "validate":
        feedback = generate_ai_feedback(
            target_path,
            do_render=False,
            include_critique=False
        )
    elif args.command == "render":
        feedback = generate_ai_feedback(
            target_path,
            do_render=True,
            include_base64=args.base64,
            include_critique=False
        )
    elif args.command == "check":
        feedback = generate_ai_feedback(
            target_path,
            do_render=True,
            include_base64=args.base64,
            include_critique=args.critique,
            compare_golden=args.golden
        )
    elif args.command == "compare":
        feedback = generate_ai_feedback(
            target_path,
            do_render=True,
            include_base64=args.base64,
            include_critique=False,
            compare_golden=True
        )
    elif args.command == "batch":
        # Process all .hyuiml files in directory
        results = []
        for hyuiml_file in target_path.rglob("*.hyuiml"):
            if "_old" not in str(hyuiml_file):
                fb = generate_ai_feedback(
                    hyuiml_file,
                    do_render=True,
                    include_base64=False,
                    include_critique=False
                )
                results.append({"file": str(hyuiml_file), "valid": fb.validation["valid"]})
        print(json.dumps({"batch_results": results}, indent=2))
        return
    
    print(feedback.to_json())

if __name__ == "__main__":
    main()

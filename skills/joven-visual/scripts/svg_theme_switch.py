#!/usr/bin/env python3
"""Zero-dependency SVG CSS-variable theme switcher & flattener for joven-visual."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT_BLOCK_RE = re.compile(r"(:root\s*\{)([^}]*)(\})", re.S)
DECL_RE = re.compile(r"(--[A-Za-z0-9_-]+)\s*:\s*([^;]+);")
VAR_REF_RE = re.compile(r"var\(\s*(--[A-Za-z0-9_-]+)(?:\s*,\s*([^)]+))?\s*\)")

THEMES_DIR = Path(__file__).resolve().parents[1] / "themes"


def load_theme(theme_arg: str) -> tuple[str, dict[str, str]]:
    """Load a theme JSON by built-in name or explicit file path."""
    candidate = Path(theme_arg)
    if candidate.is_file():
        path = candidate
        name = candidate.stem
    else:
        path = THEMES_DIR / f"{theme_arg}.json"
        if not path.is_file():
            available = sorted(p.stem for p in THEMES_DIR.glob("*.json"))
            raise FileNotFoundError(
                f"Theme '{theme_arg}' not found. Available: {', '.join(available)} (or pass a JSON path)."
            )
        name = theme_arg

    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"Theme JSON must be an object: {path}")
    variables = {str(k): str(v) for k, v in raw.items() if str(k).startswith("--")}
    return name, variables


def parse_root_vars(svg_text: str) -> dict[str, str]:
    match = ROOT_BLOCK_RE.search(svg_text)
    if not match:
        return {}
    return {k.strip(): v.strip() for k, v in DECL_RE.findall(match.group(2))}


def switch_theme(svg_text: str, theme_vars: dict[str, str]) -> str:
    """Replace matching CSS custom properties inside :root without altering var() refs."""
    match = ROOT_BLOCK_RE.search(svg_text)
    if not match:
        raise ValueError("Input SVG has no ':root { ... }' CSS custom property block.")

    existing = parse_root_vars(svg_text)
    merged = dict(existing)
    merged.update(theme_vars)

    lines = [f"    {key}: {value};" for key, value in merged.items()]
    new_block = f"{match.group(1)}\n" + "\n".join(lines) + f"\n  {match.group(3)}"
    return svg_text[: match.start()] + new_block + svg_text[match.end() :]


def flatten_vars(svg_text: str, theme_vars: dict[str, str] | None = None) -> str:
    """Inline all var(--...) references with literal color values and drop :root declarations."""
    resolved = parse_root_vars(svg_text)
    if theme_vars:
        resolved.update(theme_vars)

    missing: list[str] = []

    def _replace(m: re.Match[str]) -> str:
        var_name = m.group(1)
        fallback = m.group(2)
        if var_name in resolved:
            return resolved[var_name]
        if fallback is not None:
            return fallback.strip()
        missing.append(var_name)
        return m.group(0)

    flattened = VAR_REF_RE.sub(_replace, svg_text)
    if missing:
        unique = ", ".join(sorted(set(missing)))
        raise ValueError(f"Unresolved CSS variables while flattening: {unique}")

    # Remove :root block cleanly so legacy renderers (librsvg/Pillow) parse cleanly.
    flattened = ROOT_BLOCK_RE.sub("", flattened)
    return flattened


def export_png(svg_path: Path, png_path: Path, scale: int = 2) -> tuple[bool, str]:
    """Export SVG to PNG using an available local tool without auto-installing anything."""
    rsvg = shutil.which("rsvg-convert")
    if rsvg:
        cmd = [rsvg, "-z", str(scale), "-o", str(png_path), str(svg_path)]
        proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
        if proc.returncode == 0 and png_path.is_file():
            return True, f"rsvg-convert ({png_path})"
        return False, f"rsvg-convert failed: {proc.stderr.strip()}"

    resvg = shutil.which("resvg")
    if resvg:
        cmd = [resvg, "--zoom", str(scale), str(svg_path), str(png_path)]
        proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
        if proc.returncode == 0 and png_path.is_file():
            return True, f"resvg ({png_path})"
        return False, f"resvg failed: {proc.stderr.strip()}"

    return False, "No local SVG rasterizer found (install librsvg/rsvg-convert or resvg to enable --png)."


def main() -> int:
    parser = argparse.ArgumentParser(description="Switch or flatten CSS variable themes on offline SVGs.")
    parser.add_argument("svg", type=Path, help="Input SVG file path.")
    parser.add_argument("--theme", default="light", help="Theme name in themes/ or path to JSON.")
    parser.add_argument("--output", type=Path, help="Output SVG path.")
    parser.add_argument("--flatten", action="store_true", help="Inline CSS variables into literal colors.")
    parser.add_argument("--png", action="store_true", help="Also export @Nx PNG if local rasterizer exists.")
    parser.add_argument("--scale", type=int, default=2, help="PNG zoom scale factor (default: 2).")
    args = parser.parse_args()

    if not args.svg.is_file():
        print(f"Input SVG not found: {args.svg}", file=sys.stderr)
        return 2

    theme_name, theme_vars = load_theme(args.theme)
    source = args.svg.read_text(encoding="utf-8")

    if args.flatten:
        output_text = flatten_vars(source, theme_vars)
        default_out = args.svg.with_name(f"{args.svg.stem}.{theme_name}.flat.svg")
    else:
        output_text = switch_theme(source, theme_vars)
        default_out = args.svg.with_name(f"{args.svg.stem}.{theme_name}.svg")

    out_path = args.output or default_out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output_text, encoding="utf-8")

    result: dict[str, object] = {
        "input": str(args.svg),
        "output": str(out_path),
        "theme": theme_name,
        "flattened": args.flatten,
    }

    if args.png:
        png_target = out_path.with_name(f"{out_path.stem}@{args.scale}x.png")
        flat_source = flatten_vars(source, theme_vars) if not args.flatten else output_text
        flat_tmp = out_path if args.flatten else out_path.with_name(f".{out_path.stem}.tmp-flat.svg")
        try:
            if not args.flatten:
                flat_tmp.write_text(flat_source, encoding="utf-8")
            ok, msg = export_png(flat_tmp, png_target, scale=args.scale)
            result["png"] = msg if ok else None
            if not ok:
                result["png_warning"] = msg
        finally:
            if not args.flatten and flat_tmp.exists():
                flat_tmp.unlink()

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts/svg_theme_switch.py"
SPEC = importlib.util.spec_from_file_location("svg_theme_switch", MODULE_PATH)
assert SPEC and SPEC.loader
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)

SAMPLE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 120">
  <style>
    :root {
      --bg: #0f172a;
      --mask: #0f172a;
      --text: #ffffff;
      --color-primary-fill: rgba(8,51,68,0.4);
      --color-primary-stroke: #22d3ee;
    }
    text { font-family: sans-serif; }
  </style>
  <rect width="100%" height="100%" fill="var(--bg)"/>
  <rect x="20" y="20" width="200" height="60" rx="6" fill="var(--mask)"/>
  <rect x="20" y="20" width="200" height="60" rx="6" fill="var(--color-primary-fill)" stroke="var(--color-primary-stroke)"/>
  <text x="120" y="55" fill="var(--text)" text-anchor="middle">测试</text>
</svg>
"""


class SvgThemeSwitchTests(unittest.TestCase):
    def test_switch_theme_replaces_root_and_keeps_var_refs(self) -> None:
        _, light = MOD.load_theme("light")
        out = MOD.switch_theme(SAMPLE_SVG, light)
        self.assertIn("--bg: #f8fafc;", out)
        self.assertIn("--mask: #f8fafc;", out)
        self.assertIn("--text: #0f172a;", out)
        self.assertIn('fill="var(--bg)"', out)
        self.assertIn('fill="var(--mask)"', out)

    def test_custom_theme_preserves_unspecified_vars(self) -> None:
        out = MOD.switch_theme(SAMPLE_SVG, {"--bg": "#111111"})
        self.assertIn("--bg: #111111;", out)
        self.assertIn("--text: #ffffff;", out)

    def test_flatten_inlines_values_and_drops_root(self) -> None:
        _, light = MOD.load_theme("light")
        out = MOD.flatten_vars(SAMPLE_SVG, light)
        self.assertNotIn("var(--", out)
        self.assertNotIn(":root", out)
        self.assertIn('fill="#f8fafc"', out)
        self.assertIn('stroke="#0891b2"', out)

    def test_flatten_raises_on_missing_variable(self) -> None:
        broken = SAMPLE_SVG.replace("var(--text)", "var(--does-not-exist)")
        with self.assertRaises(ValueError):
            MOD.flatten_vars(broken)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Probe local routes used by joven-trend without exposing credentials."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def _first_existing(candidates: list[Path]) -> Path | None:
    for candidate in candidates:
        expanded = candidate.expanduser()
        if expanded.is_file():
            return expanded.resolve()
    return None


def _last30_script() -> Path | None:
    return _first_existing(
        [
            Path.home() / ".agents/skills/last30days/scripts/last30days.py",
            Path.home() / ".claude/skills/last30days/scripts/last30days.py",
            Path.home() / ".codex/skills/last30days/scripts/last30days.py",
        ]
    )


def _grok_wrapper() -> Path | None:
    here = Path(__file__).resolve().parent
    return _first_existing(
        [
            here / "run_search.py",
            Path.home() / ".agents/skills/joven-trend/scripts/run_search.py",
            Path.home() / ".claude/skills/joven-trend/scripts/run_search.py",
            Path.home() / ".codex/skills/joven-trend/scripts/run_search.py",
        ]
    )


def _extract_json_object(text: str) -> dict[str, Any] | None:
    decoder = json.JSONDecoder()
    for index, char in enumerate(text):
        if char != "{":
            continue
        try:
            value, _ = decoder.raw_decode(text[index:])
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            return value
    return None


def _last30_diagnose(script: Path) -> tuple[dict[str, Any] | None, str | None]:
    try:
        completed = subprocess.run(
            [sys.executable, str(script), "--diagnose"],
            check=False,
            capture_output=True,
            text=True,
            timeout=45,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, f"diagnose_failed:{type(exc).__name__}"

    report = _extract_json_object(completed.stdout)
    if report is None:
        return None, f"diagnose_unreadable:exit_{completed.returncode}"
    return report, None


def build_report(run_diagnose: bool = True) -> dict[str, Any]:
    last30 = _last30_script()
    grok_wrapper = _grok_wrapper()
    grok_bin = _first_existing([Path.home() / ".grok/bin/grok"])
    yt_dlp = shutil.which("yt-dlp")

    diagnose: dict[str, Any] | None = None
    diagnose_error: str | None = None
    if run_diagnose and last30:
        diagnose, diagnose_error = _last30_diagnose(last30)

    def last30_ready(key: str) -> bool | None:
        if diagnose is None:
            return None
        value = diagnose.get(key)
        return value if isinstance(value, bool) else None

    grok_local_ready = bool(grok_wrapper and grok_bin)
    youtube_ready = bool((last30 and yt_dlp and last30_ready("youtube") is not False) or yt_dlp)

    return {
        "schema_version": 2,
        "routes": {
            "x": {
                "status": "ready" if grok_local_ready else "fallback_public_web",
                "route": "builtin_grok_live_search",
                "note": "Uses built-in scripts/run_search.py with current default Grok model.",
            },
            "reddit": {
                "status": "ready_with_date_verification" if grok_local_ready else "fallback_public_web",
                "route": "builtin_grok_plus_old_reddit_verify",
                "note": "Verifies publication dates via old.reddit.com when reachable.",
            },
            "youtube": {
                "status": "ready" if youtube_ready else "fallback_public_web",
                "route": "last30days_strict_filter" if last30 else "yt_dlp_or_web",
            },
            "bilibili": {"status": "ready" if yt_dlp else "browser_or_web_required", "route": "public_video_search"},
            "douyin": {"status": "browser_required", "route": "public_platform_search"},
            "video_accounts": {"status": "browser_required", "route": "public_platform_search"},
            "xiaohongshu": {"status": "browser_required", "route": "public_platform_search"},
            "hackernews": {
                "status": "ready",
                "route": "last30days_strict_filter"
                if last30 and last30_ready("hackernews") is not False
                else "builtin_algolia_strict_window",
            },
            "github": {
                "status": "ready",
                "route": "builtin_github_public_api",
                "note": "Keyless official GitHub REST search filtered by pushed date.",
            },
            "public_web": {"status": "agent_tool_required", "route": "public_web_search"},
        },
        "tools": {
            "builtin_grok_wrapper": str(grok_wrapper) if grok_wrapper else None,
            "grok_binary": str(grok_bin) if grok_bin else None,
            "yt_dlp": yt_dlp,
            "last30days_script": str(last30) if last30 else None,
        },
        "last30days_diagnose": diagnose,
        "diagnose_error": diagnose_error,
        "warnings": [
            "This probe checks local route readiness, not topic result volume.",
            "Restricted sandboxes may block ~/.grok session access even when Grok CLI is logged in.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Probe joven-trend local creator research routes.")
    parser.add_argument(
        "--no-last30-diagnose",
        action="store_true",
        help="Skip running last30days --diagnose.",
    )
    args = parser.parse_args()
    print(json.dumps(build_report(not args.no_last30_diagnose), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

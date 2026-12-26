#!/usr/bin/env python3
"""Collect recent trends via optional last30days OR built-in keyless public APIs.

Built-in keyless fallback (zero cookies, zero Keychain, zero API keys):
- Hacker News Algolia official public search_by_date JSON API
- GitHub official public repository search REST API
- Local yt-dlp metadata search for YouTube (if installed)
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Iterable


REPORT_MARKERS = {"topic", "range", "youtube", "hackernews", "polymarket"}
USER_AGENT = "JovenSkills-TrendCollector/2.0 (keyless public metadata)"
MODE_LIMITS = {
    "quick": {"hn": 15, "github": 10, "youtube": 5},
    "balanced": {"hn": 30, "github": 20, "youtube": 8},
    "deep": {"hn": 50, "github": 30, "youtube": 12},
}


def locate_last30days() -> Path | None:
    candidates = [
        Path.home() / ".claude/skills/last30days/scripts/last30days.py",
        Path.home() / ".agents/skills/last30days/scripts/last30days.py",
        Path.home() / ".codex/skills/last30days/scripts/last30days.py",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    return None


def extract_report(text: str) -> dict[str, Any]:
    decoder = json.JSONDecoder()
    candidates: list[dict[str, Any]] = []
    for index, char in enumerate(text):
        if char != "{":
            continue
        try:
            value, _ = decoder.raw_decode(text[index:])
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            candidates.append(value)

    for value in candidates:
        if len(REPORT_MARKERS.intersection(value.keys())) >= 2:
            return value
    raise ValueError("No last30days JSON report found in command output")


def parse_item_date(item: dict[str, Any]) -> date | None:
    keys = (
        "date",
        "upload_date",
        "published_at",
        "publishedAt",
        "created_at",
        "pushed_at",
        "timestamp",
    )
    for key in keys:
        raw = item.get(key)
        if raw in (None, ""):
            continue
        if isinstance(raw, (int, float)):
            try:
                return datetime.fromtimestamp(raw, tz=timezone.utc).date()
            except (OverflowError, OSError, ValueError):
                continue
        value = str(raw).strip()
        for fmt in ("%Y-%m-%d", "%Y%m%d", "%Y-%m-%dT%H:%M:%S%z"):
            try:
                return datetime.strptime(value.replace("Z", "+0000"), fmt).date()
            except ValueError:
                continue
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00")).date()
        except ValueError:
            continue
    return None


def partition_by_window(
    items: Iterable[dict[str, Any]], start: date, end: date
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    recent: list[dict[str, Any]] = []
    old: list[dict[str, Any]] = []
    undated: list[dict[str, Any]] = []
    for item in items:
        item_date = parse_item_date(item)
        if item_date is None:
            undated.append(item)
        elif start <= item_date <= end:
            recent.append(item)
        else:
            old.append(item)
    return recent, old, undated


def _list_field(report: dict[str, Any], key: str) -> list[dict[str, Any]]:
    value = report.get(key, [])
    if isinstance(value, list):
        return [item for item in value if isinstance(item, dict)]
    if isinstance(value, dict):
        for child_key in ("items", "results", "videos", "posts", "markets"):
            child = value.get(child_key)
            if isinstance(child, list):
                return [item for item in child if isinstance(item, dict)]
    return []


def _default_fetch_json(url: str, timeout: int, headers: dict[str, str] | None = None) -> dict[str, Any]:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object from {url}")
    return data


def _normalize_hn_hits(payload: dict[str, Any]) -> list[dict[str, Any]]:
    hits = payload.get("hits", [])
    if not isinstance(hits, list):
        return []
    out: list[dict[str, Any]] = []
    for hit in hits:
        if not isinstance(hit, dict):
            continue
        object_id = str(hit.get("objectID") or "").strip()
        hn_url = f"https://news.ycombinator.com/item?id={object_id}" if object_id else None
        out.append(
            {
                "title": hit.get("title") or hit.get("story_title") or "",
                "url": hit.get("url") or hn_url,
                "hn_url": hn_url,
                "author": hit.get("author"),
                "points": hit.get("points") or 0,
                "num_comments": hit.get("num_comments") or 0,
                "created_at": hit.get("created_at"),
                "date": hit.get("created_at"),
                "source": "hackernews",
            }
        )
    return out


def _normalize_github_items(payload: dict[str, Any]) -> list[dict[str, Any]]:
    items = payload.get("items", [])
    if not isinstance(items, list):
        return []
    out: list[dict[str, Any]] = []
    for repo in items:
        if not isinstance(repo, dict):
            continue
        pushed = repo.get("pushed_at")
        created = repo.get("created_at")
        out.append(
            {
                "title": repo.get("full_name") or "",
                "description": repo.get("description") or "",
                "url": repo.get("html_url"),
                "stars": repo.get("stargazers_count") or 0,
                "forks": repo.get("forks_count") or 0,
                "language": repo.get("language"),
                "created_at": created,
                "pushed_at": pushed,
                "date": pushed or created,
                "source": "github",
            }
        )
    return out


def _default_ytdlp_search(query: str, limit: int, timeout: int) -> tuple[list[dict[str, Any]], str | None]:
    yt_dlp = shutil.which("yt-dlp")
    if not yt_dlp:
        return [], "yt-dlp not installed"
    cmd = [
        yt_dlp,
        "--no-playlist",
        "--skip-download",
        "--no-warnings",
        "--dump-json",
        f"ytsearch{limit}:{query}",
    ]
    try:
        completed = subprocess.run(
            cmd,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return [], f"yt-dlp timed out after {timeout}s"
    except OSError as exc:
        return [], f"yt-dlp execution failed: {exc}"

    items: list[dict[str, Any]] = []
    for line in completed.stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(entry, dict):
            continue
        vid = entry.get("id")
        items.append(
            {
                "title": entry.get("title") or "",
                "url": entry.get("webpage_url") or (f"https://www.youtube.com/watch?v={vid}" if vid else None),
                "channel": entry.get("uploader") or entry.get("channel"),
                "view_count": entry.get("view_count"),
                "like_count": entry.get("like_count"),
                "duration": entry.get("duration"),
                "upload_date": entry.get("upload_date"),
                "timestamp": entry.get("timestamp"),
                "source": "youtube",
            }
        )

    if completed.returncode != 0 and not items:
        tail = completed.stderr.strip()[-240:]
        return [], f"yt-dlp exited {completed.returncode}: {tail}" if tail else f"yt-dlp exited {completed.returncode}"
    return items, None


def collect_builtin_keyless(
    topic: str,
    video_query: str,
    days: int,
    mode: str,
    timeout: int,
    *,
    fetch_json: Callable[[str, int, dict[str, str] | None], dict[str, Any]] = _default_fetch_json,
    ytdlp_runner: Callable[[str, int, int], tuple[list[dict[str, Any]], str | None]] = _default_ytdlp_search,
    today: date | None = None,
) -> dict[str, Any]:
    """Collect recent HN, GitHub, and YouTube metadata without cookies, keys, or Keychain."""
    end = today or datetime.now(timezone.utc).date()
    start = end - timedelta(days=days - 1)
    start_dt = datetime(start.year, start.month, start.day, tzinfo=timezone.utc)
    start_unix = int(start_dt.timestamp())
    limits = MODE_LIMITS.get(mode, MODE_LIMITS["quick"])
    http_timeout = max(5, min(timeout, 25))
    yt_timeout = max(10, min(timeout, 45))

    warnings: list[str] = []
    source_status: dict[str, str] = {
        "last30days": "not_installed_using_builtin",
        "x": "not_requested",
        "reddit": "not_requested",
        "polymarket": "not_requested",
    }

    # 1. Hacker News Algolia official public search_by_date API
    hn_raw: list[dict[str, Any]] = []
    hn_query = urllib.parse.urlencode(
        {
            "query": topic,
            "tags": "story",
            "numericFilters": f"created_at_i>{start_unix}",
            "hitsPerPage": str(limits["hn"]),
        }
    )
    hn_url = f"https://hn.algolia.com/api/v1/search_by_date?{hn_query}"
    try:
        hn_payload = fetch_json(hn_url, http_timeout, None)
        hn_raw = _normalize_hn_hits(hn_payload)
        source_status["hackernews"] = "ok"
    except (urllib.error.URLError, TimeoutError, ValueError, OSError) as exc:
        source_status["hackernews"] = "unavailable"
        warnings.append(f"hackernews keyless API failed: {exc}")

    # 2. GitHub official public search API (recent repos pushed in window)
    gh_raw: list[dict[str, Any]] = []
    gh_q = f"{video_query} pushed:>={start.isoformat()}"
    gh_params = urllib.parse.urlencode(
        {
            "q": gh_q,
            "sort": "stars",
            "order": "desc",
            "per_page": str(limits["github"]),
        }
    )
    gh_url = f"https://api.github.com/search/repositories?{gh_params}"
    try:
        gh_payload = fetch_json(gh_url, http_timeout, {"Accept": "application/vnd.github+json"})
        gh_raw = _normalize_github_items(gh_payload)
        source_status["github"] = "ok"
    except (urllib.error.URLError, TimeoutError, ValueError, OSError) as exc:
        source_status["github"] = "unavailable"
        warnings.append(f"github public API failed: {exc}")

    # 3. YouTube via local yt-dlp (optional, zero cookies)
    yt_raw, yt_err = ytdlp_runner(video_query, limits["youtube"], yt_timeout)
    if yt_err:
        source_status["youtube"] = "degraded" if yt_raw else "unavailable"
        warnings.append(f"youtube yt-dlp: {yt_err}")
    else:
        source_status["youtube"] = "ok"

    yt_recent, yt_old, yt_undated = partition_by_window(yt_raw, start, end)
    hn_recent, hn_old, hn_undated = partition_by_window(hn_raw, start, end)
    gh_recent, gh_old, gh_undated = partition_by_window(gh_raw, start, end)

    if yt_old or yt_undated:
        warnings.append("Older or undated YouTube results were moved to background and are not counted as recent.")
    if hn_old or hn_undated:
        warnings.append("Older or undated Hacker News results were moved to background and are not counted as recent.")
    if gh_old or gh_undated:
        warnings.append("Older or undated GitHub repos were moved to background and are not counted as recent.")

    return {
        "schema_version": 2,
        "collector_mode": "builtin_keyless",
        "topic": topic,
        "source_query": video_query,
        "window": {"from": start.isoformat(), "to": end.isoformat(), "days": days},
        "source_status": source_status,
        "recent": {
            "youtube": yt_recent,
            "hackernews": hn_recent,
            "github": gh_recent,
            "polymarket": [],
        },
        "background": {
            "youtube": yt_old,
            "hackernews": hn_old,
            "github": gh_old,
            "undated": yt_undated + hn_undated + gh_undated,
        },
        "counts": {
            "youtube_recent": len(yt_recent),
            "youtube_background": len(yt_old) + len(yt_undated),
            "hackernews_recent": len(hn_recent),
            "hackernews_background": len(hn_old) + len(hn_undated),
            "github_recent": len(gh_recent),
            "github_background": len(gh_old) + len(gh_undated),
            "polymarket_active": 0,
        },
        "warnings": warnings,
    }


def collect(
    topic: str,
    video_query: str,
    days: int,
    mode: str,
    timeout: int,
    last30_script: Path,
    include_markets: bool = False,
) -> dict[str, Any]:
    end = datetime.now(timezone.utc).date()
    start = end - timedelta(days=days - 1)

    with tempfile.TemporaryDirectory(prefix="joven-trend-") as temp_dir:
        command = [
            sys.executable,
            str(last30_script),
            video_query,
            "--emit=json",
            "--search=youtube,hn" if not include_markets else "--search=youtube,hn,polymarket",
            f"--days={days}",
            "--no-native-web",
            f"--save-dir={temp_dir}",
        ]
        if mode == "quick":
            command.append("--quick")
        elif mode == "deep":
            command.append("--deep")

        try:
            completed = subprocess.run(
                command,
                check=False,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired as exc:
            return {
                "schema_version": 1,
                "collector_mode": "last30days",
                "topic": topic,
                "source_query": video_query,
                "window": {"from": start.isoformat(), "to": end.isoformat(), "days": days},
                "source_status": {"last30days": "unavailable"},
                "recent": {"youtube": [], "hackernews": [], "polymarket": []},
                "background": {"youtube": [], "hackernews": [], "undated": []},
                "warnings": [f"last30days timed out after {exc.timeout} seconds"],
            }

    warnings: list[str] = []
    try:
        report = extract_report(completed.stdout)
    except ValueError as exc:
        stderr_tail = completed.stderr.strip()[-500:]
        warnings.append(str(exc))
        if stderr_tail:
            warnings.append(f"stderr_tail: {stderr_tail}")
        return {
            "schema_version": 1,
            "collector_mode": "last30days",
            "topic": topic,
            "source_query": video_query,
            "window": {"from": start.isoformat(), "to": end.isoformat(), "days": days},
            "source_status": {
                "last30days": "unavailable" if completed.returncode else "degraded"
            },
            "recent": {"youtube": [], "hackernews": [], "polymarket": []},
            "background": {"youtube": [], "hackernews": [], "undated": []},
            "warnings": warnings,
        }

    youtube = _list_field(report, "youtube")
    hackernews = _list_field(report, "hackernews") or _list_field(report, "hn")
    polymarket = _list_field(report, "polymarket")

    yt_recent, yt_old, yt_undated = partition_by_window(youtube, start, end)
    hn_recent, hn_old, hn_undated = partition_by_window(hackernews, start, end)

    if yt_old or yt_undated:
        warnings.append(
            "Older or undated YouTube results were moved to background and are not counted as recent."
        )
    if hn_old or hn_undated:
        warnings.append(
            "Older or undated Hacker News results were moved to background and are not counted as recent."
        )
    if completed.returncode:
        warnings.append(f"last30days exited with status {completed.returncode}; inspect source coverage.")

    return {
        "schema_version": 1,
        "collector_mode": "last30days",
        "topic": topic,
        "source_query": video_query,
        "window": {"from": start.isoformat(), "to": end.isoformat(), "days": days},
        "source_status": {
            "last30days": "ok" if completed.returncode == 0 else "degraded",
            "youtube": "ok" if youtube or completed.returncode == 0 else "degraded",
            "hackernews": "ok" if hackernews or completed.returncode == 0 else "degraded",
            "polymarket": "ok" if polymarket or completed.returncode == 0 else "degraded",
            "x": "not_requested",
            "reddit": "not_requested",
        },
        "recent": {
            "youtube": yt_recent,
            "hackernews": hn_recent,
            "polymarket": polymarket,
        },
        "background": {
            "youtube": yt_old,
            "hackernews": hn_old,
            "undated": yt_undated + hn_undated,
        },
        "counts": {
            "youtube_recent": len(yt_recent),
            "youtube_background": len(yt_old) + len(yt_undated),
            "hackernews_recent": len(hn_recent),
            "hackernews_background": len(hn_old) + len(hn_undated),
            "polymarket_active": len(polymarket),
        },
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Collect YouTube/HN/GitHub via optional last30days or built-in keyless public APIs."
    )
    parser.add_argument("--topic", required=True, help="Human-readable research topic.")
    parser.add_argument(
        "--video-query",
        required=True,
        help="Short YouTube/GitHub-oriented query, normally 3-6 words in one language.",
    )
    parser.add_argument("--days", type=int, default=30, choices=range(1, 31), metavar="1-30")
    parser.add_argument("--mode", choices=("quick", "balanced", "deep"), default="quick")
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--last30-script", type=Path, help="Override the last30days script path.")
    parser.add_argument(
        "--collector",
        choices=("auto", "builtin", "last30days"),
        default="auto",
        help="Collection backend: auto (default), builtin keyless APIs, or external last30days.",
    )
    parser.add_argument("--include-markets", action="store_true", help="Also query Polymarket when using last30days.")
    args = parser.parse_args()

    if args.last30_script:
        explicit = args.last30_script.expanduser().resolve()
        if not explicit.is_file():
            print("last30days script not found", file=sys.stderr)
            return 2
        result = collect(
            topic=args.topic,
            video_query=args.video_query,
            days=args.days,
            mode=args.mode,
            timeout=args.timeout,
            last30_script=explicit,
            include_markets=args.include_markets,
        )
    elif args.collector == "builtin":
        result = collect_builtin_keyless(
            topic=args.topic,
            video_query=args.video_query,
            days=args.days,
            mode=args.mode,
            timeout=args.timeout,
        )
    elif args.collector == "last30days":
        script = locate_last30days()
        if not script or not script.is_file():
            print("last30days script not found", file=sys.stderr)
            return 2
        result = collect(
            topic=args.topic,
            video_query=args.video_query,
            days=args.days,
            mode=args.mode,
            timeout=args.timeout,
            last30_script=script,
            include_markets=args.include_markets,
        )
    else:
        script = locate_last30days()
        if script and script.is_file():
            result = collect(
                topic=args.topic,
                video_query=args.video_query,
                days=args.days,
                mode=args.mode,
                timeout=args.timeout,
                last30_script=script,
                include_markets=args.include_markets,
            )
        else:
            result = collect_builtin_keyless(
                topic=args.topic,
                video_query=args.video_query,
                days=args.days,
                mode=args.mode,
                timeout=args.timeout,
            )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "output": str(args.output.resolve()),
                "collector_mode": result.get("collector_mode"),
                "source_status": result["source_status"],
                "counts": result.get("counts", {}),
                "warnings": result.get("warnings", []),
            },
            ensure_ascii=False,
            indent=2,
        )
    )

    if result.get("collector_mode") == "builtin_keyless":
        any_ok = any(
            result["source_status"].get(k) in ("ok", "degraded")
            for k in ("hackernews", "github", "youtube")
        )
        return 0 if any_ok else 1
    return 0 if result["source_status"]["last30days"] != "unavailable" else 1


if __name__ == "__main__":
    raise SystemExit(main())

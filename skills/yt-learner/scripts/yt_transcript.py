#!/usr/bin/env python3
"""
yt_transcript.py — YouTube Transcript Extractor for yt-learner skill.

Uses youtube-transcript-api v1.2.3+ (instance-based API).
The old static methods (get_transcript, list_transcripts) were REMOVED in v1.2.0.

Usage:
    python yt_transcript.py <youtube_url_or_id> [--languages it en] [--format json|text|timestamped] [--output file.json]
    python yt_transcript.py --install   # Install youtube-transcript-api
    python yt_transcript.py --list-languages <youtube_url_or_id>  # List available transcript languages
"""

import sys
import re
import json
import argparse
import subprocess
from pathlib import Path


# ─── Video ID Extraction ──────────────────────────────────────────────────

def extract_video_id(url_or_id: str) -> str:
    """
    Extract YouTube video ID from various URL formats or a bare 11-char ID.

    Supported formats:
      - https://www.youtube.com/watch?v=VIDEO_ID
      - https://youtu.be/VIDEO_ID
      - https://youtube.com/embed/VIDEO_ID
      - https://youtube.com/shorts/VIDEO_ID
      - https://www.youtube.com/live/VIDEO_ID
      - https://youtube.com/watch?v=VIDEO_ID&list=...&t=...
      - VIDEO_ID (bare 11-character string)
    """
    url_or_id = url_or_id.strip()

    # Try structured URL patterns first
    url_patterns = [
        r'(?:youtube\.com/watch\?.*?v=)([a-zA-Z0-9_-]{11})',
        r'(?:youtu\.be/)([a-zA-Z0-9_-]{11})',
        r'(?:youtube\.com/embed/)([a-zA-Z0-9_-]{11})',
        r'(?:youtube\.com/shorts/)([a-zA-Z0-9_-]{11})',
        r'(?:youtube\.com/live/)([a-zA-Z0-9_-]{11})',
        r'(?:youtube\.com/v/)([a-zA-Z0-9_-]{11})',
    ]
    for pattern in url_patterns:
        match = re.search(pattern, url_or_id)
        if match:
            return match.group(1)

    # Bare video ID (exactly 11 alphanumeric + hyphen + underscore chars)
    if re.fullmatch(r'[a-zA-Z0-9_-]{11}', url_or_id):
        return url_or_id

    raise ValueError(
        f"Could not extract a valid YouTube video ID from: {url_or_id}\n"
        f"Provide a full YouTube URL or an 11-character video ID."
    )


# ─── Timestamp Formatting ─────────────────────────────────────────────────

def format_timestamp(seconds: float) -> str:
    """Convert seconds (float) to MM:SS or HH:MM:SS."""
    total = int(seconds)
    h, remainder = divmod(total, 3600)
    m, s = divmod(remainder, 60)
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


# ─── Dependency Check ─────────────────────────────────────────────────────

def ensure_installed():
    """Check that youtube-transcript-api is installed; exit with guidance if not."""
    try:
        import youtube_transcript_api  # noqa: F401
        return True
    except ImportError:
        print(json.dumps({
            "error": True,
            "error_type": "DependencyMissing",
            "message": (
                "youtube-transcript-api is not installed. "
                "Run:  pip install youtube-transcript-api"
            ),
        }))
        sys.exit(1)


def install_package():
    """Install youtube-transcript-api via pip."""
    print("Installing youtube-transcript-api ...", file=sys.stderr)
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "youtube-transcript-api"],
        capture_output=True, text=True,
    )
    if result.returncode == 0:
        print("Successfully installed youtube-transcript-api.", file=sys.stderr)
    else:
        print(f"Installation failed:\n{result.stderr}", file=sys.stderr)
        sys.exit(1)


# ─── List Available Languages ──────────────────────────────────────────────

def list_languages(video_id: str) -> list[dict]:
    """Return available transcript languages for a video."""
    from youtube_transcript_api import YouTubeTranscriptApi

    ytt_api = YouTubeTranscriptApi()
    transcript_list = ytt_api.list(video_id)

    languages = []
    for t in transcript_list:
        languages.append({
            "language": t.language,
            "language_code": t.language_code,
            "is_generated": t.is_generated,
            "is_translatable": t.is_translatable,
        })
    return languages


# ─── Error Mapping ─────────────────────────────────────────────────────────

ERROR_MESSAGES = {
    "TranscriptsDisabled": (
        "Transcripts are disabled for this video. "
        "The video owner has turned off subtitles/CC."
    ),
    "NoTranscriptFound": (
        "No transcript found in the requested languages. "
        "Use --list-languages to see what's available."
    ),
    "VideoUnavailable": (
        "Video is unavailable. It may be private, deleted, or region-locked."
    ),
    "TooManyRequests": (
        "Rate limited by YouTube. Wait a few minutes before trying again."
    ),
    "RequestBlocked": (
        "Request blocked by YouTube. Try again later or use a different network."
    ),
    "IpBlocked": (
        "Your IP has been blocked by YouTube. Try using a VPN or proxy."
    ),
    "PoTokenRequired": (
        "YouTube requires a PoToken (bot-detection). Try again later or from a browser session."
    ),
    "NotTranslatable": (
        "This transcript cannot be translated to the requested language."
    ),
    "TranslationLanguageNotAvailable": (
        "The requested translation language is not available for this transcript."
    ),
}


# ─── Core Transcript Fetch ─────────────────────────────────────────────────

def fetch_transcript(video_id: str, languages: list[str] | None = None) -> dict:
    """
    Fetch and structure the transcript for a YouTube video.

    Returns dict:
      video_id, language, language_code, is_generated,
      snippets (list of {text, start, duration, timestamp}),
      total_duration, snippet_count
    """
    from youtube_transcript_api import YouTubeTranscriptApi

    if languages is None:
        languages = ["it", "en", "es", "fr", "de", "pt"]

    ytt_api = YouTubeTranscriptApi()

    try:
        transcript = ytt_api.fetch(video_id, languages=languages)
    except Exception as e:
        etype = type(e).__name__
        msg = ERROR_MESSAGES.get(etype, f"Unexpected error ({etype}): {e}")
        return {
            "error": True,
            "error_type": etype,
            "message": msg,
            "video_id": video_id,
        }

    # Convert to raw dicts — safest approach across library versions
    raw_snippets = transcript.to_raw_data()

    snippets = []
    for s in raw_snippets:
        snippets.append({
            "text": s["text"],
            "start": round(s["start"], 2),
            "duration": round(s["duration"], 2),
            "timestamp": format_timestamp(s["start"]),
        })

    # Calculate total video duration from last snippet
    total_seconds = 0.0
    if snippets:
        last = snippets[-1]
        total_seconds = last["start"] + last["duration"]

    return {
        "error": False,
        "video_id": video_id,
        "language": transcript.language,
        "language_code": transcript.language_code,
        "is_generated": transcript.is_generated,
        "snippets": snippets,
        "total_duration": format_timestamp(total_seconds),
        "total_seconds": round(total_seconds, 2),
        "snippet_count": len(snippets),
    }


# ─── Output Formatters ────────────────────────────────────────────────────

def format_output(result: dict, fmt: str) -> str:
    """Format the transcript result in the requested style."""
    if result.get("error"):
        return json.dumps(result, ensure_ascii=False, indent=2)

    if fmt == "json":
        return json.dumps(result, ensure_ascii=False, indent=2)

    elif fmt == "text":
        lines = [s["text"] for s in result["snippets"]]
        return " ".join(lines)

    elif fmt == "timestamped":
        lines = []
        for s in result["snippets"]:
            lines.append(f"[{s['timestamp']}] {s['text']}")
        header = (
            f"# Transcript: {result['video_id']}\n"
            f"# Language: {result['language']} ({result['language_code']}) | "
            f"Auto-generated: {result['is_generated']} | "
            f"Duration: {result['total_duration']} | "
            f"Segments: {result['snippet_count']}\n"
            f"# {'─' * 60}\n"
        )
        return header + "\n".join(lines)

    return json.dumps(result, ensure_ascii=False, indent=2)


# ─── CLI Entry Point ──────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Extract YouTube video transcripts with timestamps."
    )
    parser.add_argument(
        "url", nargs="?", help="YouTube URL or video ID"
    )
    parser.add_argument(
        "--languages", "-l", nargs="+", default=None,
        help="Language codes in priority order (default: it en es fr de pt)"
    )
    parser.add_argument(
        "--format", "-f", choices=["json", "text", "timestamped"],
        default="json", help="Output format (default: json)"
    )
    parser.add_argument(
        "--output", "-o", help="Save output to file (default: stdout)"
    )
    parser.add_argument(
        "--install", action="store_true",
        help="Install youtube-transcript-api via pip"
    )
    parser.add_argument(
        "--list-languages", metavar="URL",
        help="List available transcript languages for a video"
    )

    args = parser.parse_args()

    # Handle --install
    if args.install:
        install_package()
        return

    # Handle --list-languages
    if args.list_languages:
        ensure_installed()
        vid = extract_video_id(args.list_languages)
        try:
            langs = list_languages(vid)
            print(json.dumps(langs, ensure_ascii=False, indent=2))
        except Exception as e:
            etype = type(e).__name__
            msg = ERROR_MESSAGES.get(etype, f"Error ({etype}): {e}")
            print(json.dumps({"error": True, "error_type": etype, "message": msg}))
            sys.exit(1)
        return

    # Main transcript extraction
    if not args.url:
        parser.error("Provide a YouTube URL or video ID, or use --install / --list-languages")

    ensure_installed()

    try:
        video_id = extract_video_id(args.url)
    except ValueError as e:
        print(json.dumps({"error": True, "error_type": "InvalidURL", "message": str(e)}))
        sys.exit(1)

    result = fetch_transcript(video_id, args.languages)

    output_str = format_output(result, args.format)

    if args.output:
        Path(args.output).write_text(output_str, encoding="utf-8")
        print(f"Saved to {args.output}", file=sys.stderr)
    else:
        print(output_str)

    # Exit with error code if fetch failed
    if result.get("error"):
        sys.exit(1)


if __name__ == "__main__":
    main()

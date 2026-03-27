# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] — 2026-03-27

### Added

- **5-phase pipeline**: Extract → Refine → Structure → Learn → Deliver
- **Python transcript extractor** (`yt_transcript.py`) using `youtube-transcript-api` v1.2.4+ instance-based API
- **Transcript refinement guide** with cleanup rules, topic segmentation, and knowledge extraction strategies
- **Obsidian-native note template** with YAML frontmatter, callouts, wikilinks, and collapsible raw transcript
- **Multi-language support** with priority system (default: it, en, es, fr, de, pt)
- **Claude memory integration** — learns key insights and saves to memory for future conversations
- **Batch processing** support for playlists and video series
- **Comprehensive error handling** with user-friendly messages for all YouTube API error types
- **Study-grade output** — notes read like lecture notes, not mechanical transcript dumps
- **Timestamp navigation** — section-level timestamp ranges for video navigation

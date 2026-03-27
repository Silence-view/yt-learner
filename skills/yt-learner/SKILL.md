---
name: yt-learner
description: >
  Learn from YouTube videos, podcasts, lectures, and any YouTube content by extracting
  transcripts with timestamps and creating structured knowledge notes. Use this skill
  whenever the user shares a YouTube link (youtube.com or youtu.be), asks to transcribe
  or learn from a video, mentions a YouTube video/podcast/lecture/tutorial they want to
  understand, says "watch this", "learn from this video", "what does this video say",
  "transcribe this", "take notes from YouTube", "riassumi questo video", "impara da
  questo video", or provides any YouTube URL. Also trigger when the user wants to extract
  knowledge from video content, create study notes from a lecture, or asks Claude to
  remember/learn what a video teaches. This skill goes beyond simple transcription —
  it refines, structures, and integrates video knowledge into Claude's memory for
  future conversations.
---

# yt-learner

Turn any YouTube video into structured knowledge that Claude can learn from and reference
in future conversations. This skill extracts transcripts with timestamps, refines the
content into topic-segmented notes, and saves key insights to memory.

## Prerequisites

The `youtube-transcript-api` Python package (v1.2.0+) must be installed. If it isn't,
install it before proceeding:

```bash
pip install youtube-transcript-api
```

Or use the bundled script:
```bash
python ${CLAUDE_SKILL_DIR}/scripts/yt_transcript.py --install
```

## Workflow Overview

The skill follows a 5-phase pipeline: **Extract → Refine → Structure → Learn → Deliver**.
Each phase builds on the previous one. Do not skip phases — the refinement and learning
steps are what make this skill valuable beyond a simple transcriber.

---

## Phase 1: Extract the Transcript

### Step 1.1: Get the Video URL

The user provides a YouTube URL or video ID. Extract the video ID from whatever format
they give you (full URL, short URL, bare ID — the script handles all formats).

### Step 1.2: Check Available Languages (Optional)

If you're unsure what languages are available, check first:

```bash
python ${CLAUDE_SKILL_DIR}/scripts/yt_transcript.py --list-languages "<youtube_url>"
```

This returns a JSON array of available languages with their codes and whether they're
auto-generated or manual. Prefer manual transcripts over auto-generated ones.

### Step 1.3: Extract the Transcript

Run the extraction script:

```bash
python ${CLAUDE_SKILL_DIR}/scripts/yt_transcript.py "<youtube_url>" --format json --output /tmp/yt_transcript_raw.json
```

**Language priority:** By default the script tries: it, en, es, fr, de, pt. Override with:
```bash
python ${CLAUDE_SKILL_DIR}/scripts/yt_transcript.py "<url>" -l it en -f json -o /tmp/yt_transcript_raw.json
```

### Step 1.4: Get Video Metadata

The transcript API doesn't provide the video title or channel name. Fetch them separately:

```
Use WebFetch on the YouTube URL to extract:
- Video title
- Channel name
- Upload date (if visible)
- Video description (first few lines — may contain useful links/chapters)
```

If WebFetch fails or isn't available, ask the user for the video title.

### Step 1.5: Read the Raw Transcript

Read the JSON output. It contains:
- `video_id`, `language`, `language_code`, `is_generated`
- `snippets`: array of `{text, start, duration, timestamp}`
- `total_duration`, `snippet_count`

If the result has `"error": true`, report the error message to the user with the specific
guidance from the error type (the script provides human-readable error descriptions).

---

## Phase 2: Refine the Transcript

This phase transforms raw transcript data into clean, readable text. The amount of work
depends on whether the transcript is auto-generated or manual.

Read `${CLAUDE_SKILL_DIR}/references/refinement-guide.md` for the complete refinement
techniques. The key steps are:

### 2.1: Cleanup

- Fix punctuation (auto-generated transcripts often lack periods and commas)
- Remove disfluencies: "um", "uh", "like", "you know" (unless meaningful)
- Fix misheard technical terms (context-dependent — use your domain knowledge)
- Rejoin broken words and fix number formatting
- Mark speaker changes if multiple speakers are present

### 2.2: Topic Segmentation

Identify natural topic boundaries in the transcript:
- Explicit transitions ("now let's discuss...", "moving on to...")
- Vocabulary shifts, long pauses, question-answer boundaries
- Create topic sections with timestamp ranges: `[MM:SS - MM:SS]`

Use the segmentation strategy table in the refinement guide to determine the appropriate
number of topics based on video duration.

### 2.3: Timestamp Strategy

Timestamps serve as **navigational anchors**, not inline clutter. The notes should read
like study notes, not like an annotated transcript.

- **Section-level timestamps:** Every topic heading gets a range `[MM:SS – MM:SS]`
- **Sparse inline timestamps:** Only for truly critical moments worth revisiting (max 1-2 per topic)
- **NO per-bullet timestamps.** This creates visual noise and destroys readability.
- The raw transcript at the bottom preserves ALL timestamps for granular lookup.

Format: `[MM:SS]` for videos under 1 hour, `[HH:MM:SS]` for longer videos.

---

## Phase 3: Structure the Knowledge

Read `${CLAUDE_SKILL_DIR}/references/video-note-template.md` for the complete output
template AND the style rules. The style rules are critical — they determine whether the
output reads like study notes or like a mechanical transcript dump.

The notes must read like something a student wrote during a lecture: flowing prose,
impersonal analytical voice, callouts for key insights, and timestamps only at section
level. Never attribute every point to the speaker ("he says", "she explains"). Just
present the knowledge directly.

Generate a structured .md file with these sections:

1. **YAML Frontmatter** — hierarchical tags (`type/video`, `topic/...`, `status/processed`)
2. **Abstract Callout** — `[!abstract]` with 3-5 sentence flowing summary (write LAST)
3. **Core Concepts Table** — 5-12 concepts with self-contained definitions (NO timestamps)
4. **Notes by Topic** — Numbered sections with timestamp ranges, flowing prose, callouts
5. **Key Takeaways** — Inside a `[!tip]` callout, bullets with bold lead-ins
6. **Resources Mentioned** — Table: Resource | Type | Context
7. **Connections** — Wikilinks to related vault notes, follow-up paths
8. **Raw Transcript** — Full timestamped transcript in a collapsible `<details>` block

### Where to Save

Save to the user's Obsidian vault if known (check ROSETTA for the path), otherwise
to the current working directory as `{video_id}_notes.md`.

---

## Phase 4: Learn from the Content

This is the phase that distinguishes yt-learner from a simple transcriber. After creating
the structured note, reflect on what the video teaches and integrate relevant knowledge
into Claude's memory system.

Read `${CLAUDE_SKILL_DIR}/references/refinement-guide.md` § Phase 4 for detailed
guidance on memory creation strategy.

### 4.1: Identify Learnable Content

Ask yourself:
- What does this video teach that's relevant to the user's work or interests?
- Are there techniques, tools, or frameworks the user might use later?
- Does this contradict or enhance something already in memory?

### 4.2: Create Memory Entries

For genuinely novel and useful insights, create memory files in the project's memory
directory. Not everything needs to be memorized — focus on:

- **Novel techniques** relevant to the user's domain
- **Tools/resources** the speaker recommends
- **Domain insights** that enhance the user's projects
- **Patterns and best practices** from experts

Each memory entry should be self-contained, timestamped, and linked back to the source video.

### 4.3: Connect to Existing Knowledge

Check if the video's content relates to:
- The user's active projects (from ROSETTA.md or memory)
- Previously processed videos
- Known user interests or learning goals

Surface these connections in your response to the user.

---

## Phase 5: Deliver the Results

### 5.1: Present to the User

Show the user a summary of what was processed:

```
★ yt-learner ─────────────────────────────────────────
Video: "{title}" by {channel}
Duration: {total_duration} | Language: {language} | Segments: {count}
Topics found: {N} | Key concepts: {N} | Takeaways: {N}
Transcript type: {manual/auto-generated}
Note saved: {file_path}
Memory entries: {N created}
──────────────────────────────────────────────────────
```

### 5.2: Highlight Key Insights

After the summary banner, present the 3-5 most valuable insights from the video,
each with its timestamp so the user can jump directly to that moment:

```
Top insights:
1. [{MM:SS}] {Insight description}
2. [{MM:SS}] {Insight description}
3. [{MM:SS}] {Insight description}
```

### 5.3: Offer Follow-up Actions

Ask the user if they want to:
- Explore a specific topic in more detail
- Process related videos
- Save additional insights to memory
- Get a quiz or flashcards from the content
- Translate the notes to another language

---

## Error Handling

The extraction script handles errors and returns structured JSON with error details.
Common scenarios and how to respond:

| Error | User-Facing Response |
|-------|---------------------|
| `DependencyMissing` | "youtube-transcript-api non installato. Eseguo `pip install youtube-transcript-api`?" |
| `TranscriptsDisabled` | "Il proprietario del video ha disabilitato i sottotitoli. Non posso estrarre la trascrizione." |
| `NoTranscriptFound` | "Nessuna trascrizione trovata nelle lingue richieste. Controllo le lingue disponibili..." Then run --list-languages and retry |
| `VideoUnavailable` | "Video non disponibile — potrebbe essere privato, eliminato o bloccato per regione." |
| `TooManyRequests` | "YouTube sta limitando le richieste. Aspetta qualche minuto e riprova." |
| `InvalidURL` | "Non riesco a estrarre l'ID video dal link fornito. Verifica che sia un URL YouTube valido." |
| `PoTokenRequired` | "YouTube richiede una verifica anti-bot. Riprova tra qualche minuto." |

---

## Batch Processing

For processing multiple videos (playlists, series), run the extraction in a loop:

```python
video_ids = ["id1", "id2", "id3"]
for vid in video_ids:
    # Extract each video, then process through Phases 2-4
```

Add a 2-3 second delay between requests to avoid rate limiting.
When processing batches, create a summary index file linking all generated notes.

---

## Tips for Best Results

- **Prefer manual transcripts** over auto-generated when both are available
- **Check the language** before processing — auto-detect may pick the wrong one
- **Long videos (>1h)**: Process the transcript in chunks of 20-30 minutes
- **Podcasts with multiple speakers**: Note speaker changes in the refinement phase
- **Technical content**: Pay extra attention to formula and code transcription accuracy
- **Music/ambient segments**: Skip [Music], [Applause] markers in the structured notes
- **Always include the raw transcript** — it's the source of truth for future reference

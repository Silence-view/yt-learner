# Video Note Template — yt-learner

This template produces notes that read like **study notes**, not mechanical transcripts.
The writing style is modeled on the user's Obsidian vault: academic-analytical tone,
flowing prose, impersonal third person, callouts for key insights, and timestamps used
sparingly as navigational anchors — not on every single line.

---

## Style Rules

These rules are non-negotiable. They reflect the user's actual writing style observed
across 90+ notes in their vault.

### Voice and Tone
- **Third person, impersonal.** Write "The key advantage is..." not "He says the key advantage is..."
- **Never attribute every point to the speaker.** The speaker's name appears in the metadata
  and maybe once in the summary. After that, the content speaks for itself.
- **Academic but accessible.** Dense with information, but every concept is explained.
  Write as if documenting for a future self who needs to recall both *what* and *why*.
- **Caveated and qualified.** Use "suggests", "consistent with", "approximately" where
  appropriate. Avoid overclaiming.
- **No casual language.** No slang, no contractions, no humor. Professional and precise.

### Prose vs. Lists
- **Flowing prose dominates.** Each topic section should be 1-3 paragraphs of continuous text.
- **Bullets only for enumerating discrete items** — a list of tools, a set of extensions,
  a sequence of steps. Never use bullets as a replacement for prose explanation.
- **Bullets with bold lead-ins** when listing: `- **Bold label** — explanation`
- **Tables for structured multi-attribute data** — comparisons, feature lists, parameter sets.

### Timestamps
- **Section-level only.** Each topic heading gets a timestamp range: `### Topic [MM:SS – MM:SS]`
- **DO NOT put timestamps on every bullet point or sentence.** This creates visual noise
  and makes notes unreadable as study material.
- **Sparse inline timestamps** only for truly critical moments worth revisiting directly
  (a key quote, a demonstration, a formula). Maximum 1-2 per topic section.
- The raw transcript at the bottom preserves all timestamps for granular reference.

### Obsidian Features
- **Callouts** with descriptive titles:
  - `> [!abstract]` — Top-of-note summary
  - `> [!tip]` — Key findings, practical takeaways
  - `> [!warning]` — Limitations, caveats, surprising findings
  - `> [!info]` — Technical details, formulas, special cases
  - `> [!example]` — Concrete examples or demonstrations
- **Wikilinks** `[[...]]` for cross-referencing related notes in the vault
- **YAML frontmatter** with hierarchical tags: `type/video`, `topic/...`, `status/...`
- **LaTeX** for any math: `$inline$` and `$$display$$`

---

## Template

```markdown
---
title: "{video_title}"
aliases: ["{short_alias}"]
tags:
  - type/video
  - topic/{primary_topic}
  - topic/{secondary_topic}
  - status/processed
source: youtube
video_id: "{video_id}"
url: "https://youtube.com/watch?v={video_id}"
channel: "{channel_name}"
language: "{language}"
auto_generated: {is_generated}
duration: "{total_duration}"
created: "{YYYY-MM-DD}"
---

# {Video Title}

> [!abstract] Overview
> {3-5 sentence flowing summary. Cover what the video teaches, why it matters, and
> who would benefit from it. Write as a self-contained abstract — a reader who never
> watches the video should understand the full value from this paragraph alone.}
>
> **Source:** [{channel_name}](https://youtube.com/watch?v={video_id}) | **Duration:** {total_duration}

## Core Concepts

| Concept | Description |
|---------|-------------|
| {concept_1} | {Self-contained definition — understandable without watching the video} |
| {concept_2} | {Self-contained definition} |
| {concept_3} | {Self-contained definition} |

## Notes

### 1. {Topic Title} [MM:SS – MM:SS]

{Flowing prose covering this topic. Write 1-3 paragraphs as if taking study notes
during a lecture. Explain the concepts, the reasoning behind them, and any implications.
Do not say "the speaker explains" on every sentence — just present the knowledge directly.

If a concrete example or demonstration is given, describe it naturally within the prose
or use a callout:}

> [!example] {Example title}
> {Description of the example or demonstration}

{Continue with more prose if needed. The goal is a coherent, readable section that
flows naturally from one idea to the next.}

### 2. {Topic Title} [MM:SS – MM:SS]

{Same flowing prose style. Create as many numbered topic sections as needed.
Each should represent a genuine theme shift in the video content.}

> [!tip] {Key finding or practical takeaway}
> {Brief explanation of why this matters or how to apply it}

### N. {Final Topic} [MM:SS – MM:SS]

{Final topic section.}

## Key Takeaways

> [!tip] Practical applications
> {3-7 bullet points, each a concrete, actionable insight from the video.
> These should answer: "What can I do with this knowledge?"}
>
> - **{Takeaway 1}** — {one-sentence explanation}
> - **{Takeaway 2}** — {one-sentence explanation}
> - **{Takeaway 3}** — {one-sentence explanation}

## Resources Mentioned

| Resource | Type | Context |
|----------|------|---------|
| {resource_1} | {tool/book/app/extension} | {How it was mentioned and why it's relevant} |
| {resource_2} | {tool/book/app/extension} | {Context} |

## Connections

- {Related topics, links to other notes in the vault using [[wikilinks]], or follow-up
  learning paths. This section ties the video's content into the broader knowledge graph.}

---

<details>
<summary>Raw transcript ({snippet_count} segments, {total_duration})</summary>

[MM:SS] {text}
[MM:SS] {text}
...

</details>
```

---

## Section Guidelines

### Abstract Callout
- Write LAST, after processing the full transcript
- Self-contained: conveys the video's full value without watching
- Flowing prose, 3-5 sentences

### Core Concepts Table
- 5-12 concepts depending on video length
- Definitions must be self-contained — no "as explained in the video"
- No timestamp column — the concepts table is a reference, not a navigation tool

### Notes (Topic Sections)
- Numbered headings with timestamp range for navigation
- **Flowing prose** — read like lecture notes, not a bullet-point dump
- Impersonal voice throughout
- Callouts for key findings (`[!tip]`), examples (`[!example]`), warnings (`[!warning]`)
- Inline timestamps only for truly critical moments (max 1-2 per section)
- Each section should be comprehensible without having read the previous one

### Key Takeaways
- Inside a `[!tip]` callout for visual consistency with the vault
- Bullet points with bold lead-ins
- Focus on actionable knowledge, not descriptions of what was said

### Resources Mentioned
- Table format: Resource | Type | Context
- Include tools, extensions, apps, books, links mentioned in the video
- Skip sponsor mentions unless genuinely useful

### Connections
- Wikilinks to related vault notes
- Suggested follow-up topics or videos
- How this content relates to the user's existing projects/interests

### Raw Transcript
- Always in a collapsible `<details>` block
- Preserves all timestamps for granular reference
- This is the "source of truth" — the notes above are the refined product

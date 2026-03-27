# Transcript Refinement Guide — yt-learner

This guide covers the techniques for transforming a raw YouTube transcript into high-quality
structured knowledge. Follow these phases in order.

---

## Phase 1: Transcript Cleanup

Raw transcripts — especially auto-generated ones — contain noise that degrades comprehension.
Clean them before any analysis.

### Common Issues and Fixes

| Issue | Example | Fix |
|-------|---------|-----|
| Missing punctuation | "so today we're going to talk about machine learning and how it" | Add periods, commas, question marks at natural pause points |
| Disfluencies | "um", "uh", "like", "you know", "sort of", "kind of" | Remove unless they carry meaning (e.g., hedging = uncertainty) |
| Repeated words | "the the", "and and" | Remove duplicates |
| Broken words | "algo rithm", "ma chine" | Rejoin split words |
| Misheard words | "no paddings" → "no paddings" might be "no padding" | Use context to fix homophone/mishearing errors |
| Missing speaker labels | Two speakers but no "[Speaker A]" markers | Infer speaker changes from context and tone shifts |
| Number formatting | "twenty three point five percent" | Convert to "23.5%" |
| Technical terms | "pie torch" → "PyTorch", "tensor flow" → "TensorFlow" | Fix technical term recognition errors |

### Auto-Generated vs Manual Transcripts

**Auto-generated** (is_generated: true):
- Expect more errors — budget extra time for cleanup
- Punctuation is usually absent or unreliable
- Technical jargon often mangled
- Speaker detection is absent

**Manual/human-created** (is_generated: false):
- Generally accurate but may still have minor errors
- Usually properly punctuated
- May include formatting like [Music], [Applause]
- Cleanup is lighter — focus on structuring, not correcting

---

## Phase 2: Topic Segmentation

### How to Identify Topic Boundaries

1. **Explicit transitions**: "Now let's move on to...", "The next thing I want to discuss...", "Speaking of..."
2. **Pause patterns**: Long gaps between snippets (>3 seconds) often indicate topic shifts
3. **Vocabulary shifts**: A sudden change in terminology signals a new topic
4. **Question-answer pairs**: A new question often starts a new topic
5. **Recap moments**: "So to summarize what we've covered..." marks topic endings

### Segmentation Strategy

For different video lengths:

| Duration | Expected Topics | Approach |
|----------|----------------|----------|
| < 10 min | 2-4 topics | Fine-grained, almost every shift |
| 10-30 min | 4-8 topics | Major theme changes only |
| 30-60 min | 6-12 topics | Group related sub-topics |
| > 60 min | 10-20 topics | Chapter-level grouping, process in chunks |

### Timestamp Mapping Rules

- Every topic section MUST have a start and end timestamp range
- Key points within topics MUST have individual timestamps
- Timestamps use the format from the transcript: `[MM:SS]` or `[HH:MM:SS]`
- Map timestamps to the NEAREST snippet start time
- If a concept spans multiple snippets, use the timestamp of the first mention

---

## Phase 3: Knowledge Extraction

### What to Extract

1. **Core concepts**: Ideas, theories, frameworks introduced or explained
2. **Definitions**: When the speaker defines a term, capture it verbatim
3. **Examples**: Concrete examples, case studies, demonstrations
4. **Formulas/Code**: Any mathematical formulas or code shown/described
5. **Data points**: Statistics, numbers, measurements cited
6. **Opinions vs Facts**: Distinguish between the speaker's opinions and established facts
7. **Actionable advice**: Steps, recommendations, best practices the viewer can apply
8. **Resources**: Books, papers, tools, links the speaker recommends

### Extraction Quality Checklist

- [ ] Every extracted concept has a source timestamp
- [ ] Definitions are self-contained (understandable without the video)
- [ ] Examples include enough context to be useful standalone
- [ ] Formulas are properly formatted (LaTeX for math, code blocks for code)
- [ ] Opinions are marked as such (attributed to the speaker)
- [ ] No hallucinated content — everything comes from the transcript

---

## Phase 4: Learning Integration

This is the most important phase — it's what makes yt-learner more than a transcriber.
The goal is to help Claude LEARN and RETAIN knowledge from the video for future conversations.

### Memory Creation Strategy

After generating the structured note, create memory entries for knowledge that would be
useful in future conversations. Not everything needs to be memorized — focus on:

1. **Novel insights**: Information that adds to Claude's ability to help the user
2. **Domain knowledge**: Technical concepts relevant to the user's projects
3. **User interests**: Topics the user chose to learn about (signals their priorities)
4. **Connections**: How this video's content relates to the user's existing work

### What to Save to Memory

Create a memory file (`~/.claude/projects/.../memory/`) when the video contains:

| Content Type | Memory Type | Example |
|-------------|-------------|---------|
| New technique/tool | `reference` | "Speaker recommends X library for Y problem" |
| Domain insight | `project` | "Video explains approach Z for trading signals" |
| User learning interest | `user` | "User is learning about topic X via YouTube" |
| Best practice | `feedback` | "Expert recommends: always do X before Y" |

### Memory File Format

```markdown
---
name: yt-{video_id}-{topic}
description: Key insight from YouTube video "{title}" — {one-line summary}
type: reference
---

From [{video_title}](https://youtube.com/watch?v={video_id}) at [{timestamp}]:

{The actual insight or knowledge, written as a clear, self-contained statement.}

**Context:** {Why this matters for the user's work}
**Source confidence:** {high|medium|low} — based on speaker expertise and transcript clarity
```

### Learning Reflection Questions

After processing each video, reflect on:

1. What did this video teach that Claude didn't know before?
2. How does this connect to the user's current projects?
3. What follow-up questions might the user have?
4. Are there contradictions with previously known information?
5. What's the quality level of this source? (established expert vs casual creator)

---

## Phase 5: Quality Assurance

### Final Checklist

Before delivering the structured note, verify:

- [ ] All timestamps are present and correctly formatted
- [ ] Executive summary accurately captures the video's content
- [ ] Topic sections cover the full video (no gaps in timestamp coverage)
- [ ] Key concepts table has 5+ entries with timestamps
- [ ] Actionable takeaways are genuinely actionable
- [ ] Raw transcript is included in collapsible section
- [ ] No hallucinated content — every claim traces to a transcript snippet
- [ ] Technical terms are correctly spelled and explained
- [ ] The note is useful STANDALONE (someone who hasn't watched the video gets value)
- [ ] YAML frontmatter is complete with all fields

### Common Mistakes to Avoid

| Mistake | Why It's Bad | Fix |
|---------|-------------|-----|
| Timestamps missing from key points | User can't navigate to that part of the video | Add timestamp to EVERY bullet point |
| Shallow summaries | "The speaker talks about X" — says nothing useful | Write WHAT the speaker says about X |
| Hallucinated details | Adding info not in the transcript | Only include what's actually said |
| Ignoring auto-generated errors | Passing through obvious transcription mistakes | Clean up in Phase 1 |
| Skipping the learning phase | Just transcribing without learning defeats the purpose | Always do Phase 4 |
| Monolithic topic sections | One giant section for a 60-min video | Segment into digestible topics |

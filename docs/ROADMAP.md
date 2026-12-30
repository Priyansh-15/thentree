# ThenTree · Release plan

[Overview](../README.md) · [Product blueprint](BLUEPRINT.md)

**Current stage** — The [command-line example](../journal.py) queries nine fictional sources, including a correction and an unverified estimate. The [tests](../test_journal.py) cover scope, dates and conflicting measurements. Saving real entries and attachments is the next step.

**Working rule** — Use the smallest working version on a real day before moving on. Fix a wrong answer, missing attachment or privacy failure before adding another way to ask questions. No launch date or user quota.

## First issue · Save a note under B and prove who can see it

**Input** — A Work project called Reporting, an Export child, a Layout sibling and a Personal project also called Reporting.

- [ ] Initialize a local database. Give workspaces, topics, sources and passages permanent IDs.
- [ ] Add a one-field composer with workspace and topic selection. Save one note each under A, B, D and P. Reopen the app and verify all four remain.
- [ ] Add a topic picker and an **Include descendants** toggle, on by default. Show dates, direct topic labels and links to the original passages.
- [ ] Check the returned source IDs for each query with automated tests. Rename A, then file another note using the old label. Reject a cycle.
- [ ] Save a short local run guide and a small example dataset with no personal information.

**Done when** B returns only its own note, A includes both Work children, A only returns its direct notes and no Work query includes P. Add C under B and confirm B now includes C while B only excludes it. This is the first usable slice of v0.1.

## v0.1 · A local journal with evidence

**Use it for** — Capturing a real day and retrieving a topic without searching messages.

- [ ] Add an Inbox, editable dates, separate Work and Personal views, a chronological timeline and the topic explorer. Support retrospective entries and plain-text references.
- [ ] Accept screenshots, PNG/JPEG images, PDFs and DOCX documents in the base version. Retain originals, show a preview or file status and link an entry to its evidence. Extract text locally, including OCR for images and scans. Provide manual selection and retry on failure.
- [ ] Keep a captured paragraph intact locally. Let the user select passages and assign them to different topics or workspaces. Show only the allowed excerpt in each view.
- [ ] Add date ranges and a simple source-linked text report. Make an empty result explicit. Include backup and restore before relying on private entries.

**Demo** — Save one paragraph describing a work task and a personal activity. Attach a sample PDF and a phone screenshot. With network access off, find each item, open its exact evidence and produce a Work report without personal text. Repeat with one unreadable file. The original must still open.

## v0.2 · Remember the same subject over time

**Use it for** — Revisiting an old initiative without accidentally creating a new project or losing a correction.

- [ ] Add aliases, dated topic moves, a name history, same-name disambiguation and reversible duplicate resolution. A related link never confers parenthood.
- [ ] Distinguish the event date, entry date and verification date. Model a correction as a revision of an observation. Record genuine improvements separately. Support current and “as known on” views.
- [ ] Surface unresolved conflicting claims. Quote a metric only with its unit, workload and source. A later guess cannot silently replace a verified result.
- [ ] Support manual categorization, visible scope controls and a basic text search alongside the tree. Preserve citations when names change.

**Demo** — Run the [nine-record fixture](BLUEPRINT.md). Verify the exact source sets below, then look up the old project alias in 2026. It must still resolve to A. Recording an old event today must not change what was knowable in 2025.

| Query | Expected result |
| --- | --- |
| Reporting in Work | E01–E08, each once |
| Reporting only | E01, E07 |
| Export | E02, E03, E04, E05, E08 |
| Export only | E02, E04, E05, E08 |
| CSV writer | E03 |
| Reporting only during 2025 | Empty |
| Reporting in Personal | E09 |
| Export time known on 19 March 2025 | 142 s, E04 |
| Current verified time | 124 s, E05 correcting E04 |

## v0.3 · Make capture effortless

**Use it for** — Writing a quick update in ordinary language, including several activities at once.

- [ ] Provide local classification suggestions for individual passages, including parent and child paths. Save first. Route uncertain entries to the Inbox. Keep a manual correction path.
- [ ] Prefer a known topic ID or alias over semantic similarity. Suggest links across long gaps. Avoid duplicate projects when capitalization or names change.
- [ ] Add one optional follow-up per capture at most. Offer Answer, Later and Skip. Allow a quiet daily prompt only when requested.
- [ ] Extract candidate facts from permitted text, OCR and documents. Highlight the source passage for confirmation. Keep inferred impact and measurements unverified.

**Demo** — Paste a weekly update with three work items, one personal achievement and an ambiguous Export mention. Check the split, skip the one clarification and resolve it later. A simulated model failure must preserve every original.

## v0.4 · Ask questions and prepare reports

**Use it for** — Assembling a review, interview example or personal reflection in minutes.

- [ ] Turn questions into editable workspace, topic, depth and time filters. Enforce the same eligibility rules as Explorer. Clarify conflicting requests instead of broadening the search.
- [ ] Add daily through annual summaries, custom ranges, purpose-specific drafts and conversational refinements. Keep the earlier filters unless the user changes them.
- [ ] Link each claim to a permissible excerpt, attachment page or image region. Group corrections with their source event. Surface uncertainty and do not invent ownership, metrics or results.
- [ ] Compare exact topic filtering with keyword search on the same questions. Add optional semantic ranking only if it helps retrieve relevant passages inside the permitted scope.

**Demo** — Ask for a Work appraisal covering 2025, then request “only Export, no children” and shorten it for an interview. Verify the citations, dates and topic IDs. Ask for an unsupported number. The correct response identifies the evidence gap.

## v1.0 · A dependable private record

**Use it for** — Relying on ThenTree across multiple review cycles.

- [ ] Verify backup restoration, source edits, deliberate deletion, stale reports and removal of derived data. Confirm that private content stays out of logs.
- [ ] Test privacy settings for every workspace, entry and attachment. Keep sync and external AI off independently. Exercise permission decisions with a local test double before considering any provider.
- [ ] Supply a reproducible local demo, test commands and a short engineering note comparing approaches. Report scope violations, missing records, stale answers, unsupported claims and query times with dataset size and environment.
- [ ] Document a failure discovered during use, the fix and its regression test. Replace planned statements in the README only with demonstrated capabilities.

**Completion check** — Reconstruct one real initiative from its first decision to its latest outcome. Trace each factual statement to the original material, then repeat on a clean local setup using fictional records. No public service is required.

## Optional later releases

Keep local mode fully usable. If needed, add separately opt-in sync and external AI processing with per-workspace, per-entry and attachment restrictions. Validate a mixed capture, revocation and offline behavior before enabling either. Consider voice input after text capture is easy. Workplace imports and Dayforth integration remain out of scope.

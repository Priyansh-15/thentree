# ThenTree · Product blueprint

[Overview](../README.md) · [Release plan](ROADMAP.md)

**Promise** — Tell ThenTree what happened. Later, ask about the exact work or personal experience you care about and trace the answer to its sources.

**First user** — An engineer who needs to remember investigations, decisions, outcomes and help given to others, plus learning and personal milestones. Dayforth handles future commitments. ThenTree records what actually happened. Neither product requires the other.

**Scope** — This is a proposed design. Success means the journal is worth using privately and another engineer can verify its behavior with fictional data. No public launch, workplace access or external account is required.

## 1. Capture without bookkeeping

One composer accepts free text, pasted updates, a structured entry, reference IDs, URLs and supporting files. A title, score or duration is never mandatory. Save the original locally first, even if classification fails. An optional end-of-day prompt stays off until enabled.

> “Reviewed the export design, fixed CSV escaping, helped a teammate reproduce a bug and finished a graph lecture at home.”

Split the note into independently addressable passages. Suggest Work → Reporting → Export for the review, its CSV writer child for the fix, Work → Miscellaneous for the unrelated help and Personal → Learning for the lecture. Preserve the words the user wrote. An uncertain passage waits in a local inbox. Let the user correct the split or move it later.

- **One optional question per capture at most.** Ask only when ambiguity or missing evidence matters. Topic or privacy ambiguity takes priority over a request for impact. Offer Answer, Later and Skip. Later is available on the entry without repeated prompts.
- **Attachments in the base release.** Accept PNG, JPEG, screenshots, PDF and DOCX. Keep the original with a local preview or clear file status. Extract available text and use local OCR for scans. A failed extraction never loses the file. An extracted metric remains unverified until confirmed.
- **Evidence.** Each claim points to a source ID, revision and original passage. For files, include a page, region or paragraph when available. Keep an ID or URL as a reference without fetching it. A URL alone cannot substantiate its contents.
- **No automatic imports.** No Jira, GitLab, Teams, mail, Dayforth, screen monitoring or other external service connections in the initial plan.

## 2. A topic survives years of silence

A topic has a permanent ID, one workspace, a display name, optional aliases and at most one parent. The ID stays the same when a name changes, a project becomes inactive or a child is added later. The name, year and folder path are labels. Keep dated records of renames and moves.

**Example** — A 2022 project called “Monthly reports” becomes “Reporting” in 2025. Both names resolve to the same Work topic A. A 2026 entry under the old name joins A. It does not create a second project or move earlier entries. A Personal topic also named “Reporting” stays independent.

### Assign a new entry

1. Honor an explicit topic selection or a trusted ID in the selected workspace.
2. Match normalized names and confirmed aliases in that workspace, including dormant topics. Use the parent path to distinguish identical names.
3. A unique match can be filed automatically. Similar wording is a suggestion. If two projects called Export exist, offer the two full paths or save to Inbox. Never merge on similarity alone.
4. For a new child, show the proposed parent before attaching it when the relationship is uncertain. Allow corrections. A mention of A within a B entry is not by itself evidence that the entry belongs to A.
5. Give each passage one primary topic. Other associations are links. Links help discovery and never expand a report. Split a passage with two independent claims so each can be quoted in its own scope.

### Query semantics

| Wording | Topic IDs allowed | Interpretation |
| --- | --- | --- |
| “Everything under Reporting” or “Reporting” | A, B, C, D | Selected node plus descendants at every depth |
| “Only Reporting”, “A itself” or “exclude children” | A | Entries owned directly by A |
| “Export” | B, C | B plus its descendants, with no A or D entries |
| “Only Export” | B | Direct entries only |
| “CSV writer” | C | A leaf contains only its own entries |
| “Reporting in Personal” | P | No Work records, even with identical labels |

Display scope, date range and workspace above every result. A breadcrumb can identify where B sits. It does not authorize any parent text in the answer. If B has no results, say so and offer a broader search. Never widen a query silently. A child created years later appears under A even when no recent entry was filed directly under A.

**Moves and mistakes** — Reject cycles and cross-workspace parents. A reparenting changes current navigation. Preserve the old relationship for a historical view. A normal date-filtered search uses the current tree and filters events by date. “As it was then” uses the tree, names and revisions known at the chosen cutoff. An explicit duplicate merge keeps old IDs as redirects, records who confirmed it and offers a reversible preview. Suggest duplicates, never erase them automatically.

## 3. Time, corrections and evidence

Keep the date an event happened separate from the date it was recorded and the date it was verified. Date ranges include both selected local calendar days. Use an exclusive upper bound at the start of the following day. Mark uncertain dates instead of inventing precision.

| Question | Rule |
| --- | --- |
| What did I do between two dates? | Include all eligible events in that interval. Collapse duplicate references to the same event. An improved measurement does not erase the earlier work. |
| What is the current result? | Use the newest verified observation of the same metric under comparable conditions, ordered by event date. A later correction to an older run cannot displace a newer run. |
| What was known by a date? | Exclude records, revisions and confirmations made after that cutoff. A current review of an old period may show a later correction to an in-period event, clearly dated. |
| What changed? | Show the sequence of observations, corrections and confirmations with their sources. |
| Which claim is true? | If comparable sources disagree and nobody has resolved it, show the disagreement. Do not silently choose by upload time or confidence. |

A **new observation** adds an event. A **correction** supersedes a specific claim about an existing event, retaining the earlier wording. Never compare different test sizes, environments or units as if they were the same series. If no verified result exists, say so. Unverified text can be surfaced as a note when relevant.

### Fictional acceptance data

Topic A is Reporting. B is Export. C is CSV writer. D is Layout. P is an unrelated Personal topic also named Reporting. The following rows are source records, so E04 and E05 are separate sources for one event.

| ID | Recorded | Topic | Source content |
| --- | --- | --- | --- |
| E01 | 10 Jan 2022 | A | Agreed on monthly reporting requirements. |
| E02 | 05 Apr 2023 | B | Chose a streaming export. |
| E03 | 07 May 2023 | C | Corrected quoting in CSV fields. |
| E04 | 18 Mar 2025 | B | Initially verified the 10,000-row export at 142 s. |
| E05 | 21 Mar 2025 | B | Corrected E04 to 124 s using page 2 of the run sheet. |
| E06 | 23 Mar 2025 | D | Approved a new invoice layout. |
| E07 | 10 Jan 2026 | A | Revisited “Monthly reports” after several years. |
| E08 | 02 Feb 2026 | B | Estimated 98 s for the same workload. Awaiting verification. |
| E09 | 03 Feb 2026 | P | Wrote a personal travel recap. |

**Expected all-time source sets** — A returns E01 through E08. A only returns E01 and E07. B returns E02, E03, E04, E05 and E08. B only omits E03. C returns E03. P returns E09. A direct in 2025 is empty. A scoped to 2025 includes E04, E05 and E06. A result as known on 19 March 2025 is 142 s. After 21 March it is 124 s. E08 cannot replace it.

## 4. Retrieve and report

- **Timeline** — Browse by event date, including late additions and corrections. Open the original source from any result.
- **Explorer** — Navigate a workspace and topic tree. Filter by dates, person, project, category or evidence status. Distinguish direct and descendant counts.
- **Ask** — Translate plain language into the same visible filters. Show the interpreted scope and let the user change it. When the requested topic is ambiguous, clarify before answering.
- **Reports** — Select a day, week, month, quarter, year or custom period. Choose a weekly update, appraisal, résumé draft, interview example, personal reflection or custom purpose. A follow-up can change emphasis or format while retaining filters and source links.

Every factual statement in a generated report needs an eligible citation. Clicking it opens the exact supporting passage. A source that contains several topics opens at the approved excerpt. Adjacent text, photos and hidden attachment pages stay outside the answer. Drafts remain editable and never modify the journal. A saved report records its filters, generation time and cited revisions. Flag it for review when evidence changes.

## 5. Privacy by default

| Control | Personal default | Work default |
| --- | --- | --- |
| Storage and search | Local | Local |
| Sync | Off | Off |
| External AI | Off | Off |
| Combined queries | Off | Off |
| Attachment sharing | Off | Off |

Configure each workspace separately. Sync and external AI are independent permissions. Apply stricter per-entry and per-file restrictions even when the workspace permits sharing. A private override blocks both. Mixed raw text and attachments stay local until reviewed and separated. Never transmit a whole mixed note because one part is eligible.

Local search, manual filing, source viewing and basic reports must work offline. Local extraction may propose topics and metrics. If optional AI is unavailable, keep the note, show the pending work and allow manual confirmation. No silent fallback to a remote model. For external processing, show the exact eligible excerpts first. Exclude hidden facts, source titles, embeddings and metadata from exports and model context.

Use permitted information only. Support local backup, restore, export and deliberate deletion. Ordinary edits preserve history. Explicit erasure removes the corresponding content from derived indexes and future report generation. Mark affected stored reports as missing evidence. Use fictional data in demonstrations.

## 6. A small implementation that can be tested

Start with one responsive interface and a local service backed by SQLite and a local attachment directory. A Java service and a TypeScript interface are reasonable starting choices. No graph database, hosted vector service or separate retrieval service is needed for the first tree.

| Record | Purpose |
| --- | --- |
| Topic, alias, parent history | Stable identity, current structure and earlier relationships |
| Source, passage, attachment | Original record, workspace-safe excerpt and evidence location |
| Event, claim revision | What happened, when, verification state and superseded claim |
| Report, citation | Reproducible scope, revisions and supporting passages |

Resolve workspace and permissions first. Expand the selected topic with a recursive query or keep just its ID. Filter by date and reading permissions, then resolve corrections and remove duplicates. Only then rank passages or pass allowed excerpts to a model. A semantic match may improve ordering within the permitted set. It cannot add a source outside it. Exhaustive reports use the full eligible set, with pagination if needed.

**Proof before complexity** — Test expected source IDs, empty results, same-name topics, corrections and blocked transmissions. Compare retrieval with a basic keyword search using the same data. Record any wrong inclusion, missing source, incorrect current fact or unsupported claim. Ship the simpler solution whenever it meets the requirement.

# ThenTree

[![ThenTree checks](https://github.com/Priyansh-15/thentree/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/Priyansh-15/thentree/actions/workflows/test.yml)

[Start here](START_HERE.md) · [Architecture](ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) · [Contributing](CONTRIBUTING.md)

**Write it once. Trace it years later.**

ThenTree is a local-first journal for work and personal milestones. It keeps entries attached to the same topic over time, so you can retrieve a whole project, one branch of it or only the decisions made at the top level.

**Working today** · A local query example with nine fictional records. It filters a topic tree and reconstructs which measurement was verified on a particular date. The journal UI, persistent storage and assistant are planned.

![The March 2025 measurement was corrected from 142 to 124 seconds. A later unverified estimate of 98 seconds stays separate.](history.svg)

## Try it locally

Python 3.10+ is sufficient. The example reads no personal files and makes no network calls.

```sh
python3 journal.py
python3 journal.py --topic B --as-of 2025-03-19
python3 journal.py --topic A --direct --start 2025-01-01 --end 2025-12-31
python3 -m unittest -v
```

The default query returns **124 seconds**. Move the knowledge cutoff back to March 19 and it returns **142 seconds**. The last query finds no direct Reporting entries in 2025, even though child topics have records. Compare the source IDs from [journal.py](journal.py) with the [expected records](docs/BLUEPRINT.md).

`--start` and `--end` filter when something happened. `--as-of` filters what had been recorded by a date. Both boundaries are inclusive. Try `--workspace Personal --topic P` for the unrelated project with the same display name.

The [tests](test_journal.py) cover direct entries, descendants, workspace boundaries, dates and corrections. The sample uses a fixed tree and a single metric. Workspace selection filters the sample data. Authentication remains future work.

[Product blueprint](docs/BLUEPRINT.md) · [Save a note and prove its scope after restart](START_HERE.md)

## Why I want this

When a performance review comes around, I piece together months of work from memory, tickets, merge requests and messages. The final change is easy to find. The earlier diagnosis, the decision that ruled out a bad approach and the time I unblocked a teammate are much easier to lose.

I want to write a couple of sentences when something happens and find the right evidence months later, even if the project has changed names.

## One project, three different questions

Imagine a **Reporting** project (A). It has two branches, **Export** (B) and **Layout** (D). **CSV writer** (C) sits under Export. Each entry belongs directly to one topic.

```mermaid
flowchart TD
    A["A · Reporting"] --> B["B · Export"]
    A --> D["D · Layout"]
    B --> C["C · CSV writer"]
    style B fill:#114b47,color:#ffffff
    style C fill:#114b47,color:#ffffff
```

The highlighted branch is the complete result scope for **Export**.

| Ask | Include | Leave out |
| --- | --- | --- |
| What did I do on Reporting? | A, B, C and D | Other projects and personal records |
| What did I do on Export? | B and C | Parent A and sibling D |
| Show only Reporting itself. | A | B, C and D |
| Show only Export itself. | B | A, C and D |

A change recorded once under CSV writer shows up once in a Reporting review. It never needs to be copied into Export or Reporting. Years later, the original topic still has the same identity.

## An answer worth trusting

> **What was the last verified export time?**
>
> **124 seconds** for the 10,000-row test on 18 March 2025. The original note said 142 seconds. A correction confirmed 124. A later 98-second estimate is still unverified.
>
> Sources · E05, corrected run sheet, page 2 · E04, original entry · E08, follow-up estimate

That is an example of the intended response. In the app, selecting a reference should open the exact supporting entry or attachment excerpt. A report for an earlier period should use only evidence eligible for that period.

## What comes first

- Capture a note, screenshot, image, PDF or document without filling out a form.
- Keep work and personal material separate, with local storage by default.
- Browse a timeline or a topic tree. Choose **Include descendants** or **This topic only**.
- Generate a dated report with source references. Add conversational capture and questions after the filtering rules work reliably.

## The engineering question

Can a journal accept a messy paragraph and produce a precise, verifiable history without leaking adjacent topics or presenting a guess as a fact?

The first test is deterministic. Given the same topic, date range and permissions, the eligible source entries must be identical whether you click a filter or ask a question. The [test cases](docs/BLUEPRINT.md) make that behavior inspectable before adding a language model.

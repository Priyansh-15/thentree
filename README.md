# ThenTree

**Write it once. Trace it years later.**

ThenTree is a local-first journal for work and personal milestones. It keeps entries attached to the same topic over time, so you can retrieve a whole project, one branch of it or only the decisions made at the top level.

> **Design preview** · The examples use fictional records. The full app is still to be built. The [blueprint](docs/BLUEPRINT.md) defines the behavior and the [roadmap](docs/ROADMAP.md) breaks it into working releases.

## Why I want this

When a performance review comes around, I piece together months of work from memory, tickets, merge requests and messages. The final change is easy to find. The earlier diagnosis, the decision that ruled out a bad approach and the time I unblocked a teammate are much easier to lose.

I want to write a couple of sentences when something happens and find the right evidence months later, even if the project has changed names.

## One project, three different questions

Imagine a **Reporting** project (A). It has two branches, **Export** (B) and **Layout** (D). **CSV writer** (C) sits under Export. Each entry belongs directly to one topic.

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

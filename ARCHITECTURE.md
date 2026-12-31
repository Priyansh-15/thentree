# How a journal answer earns its sources

[Overview](README.md) · [First persistent query](START_HERE.md) · [Product blueprint](docs/BLUEPRINT.md)

## Current reference model

[journal.py](journal.py) keeps nine fictional entries in memory. It filters the chosen subtree and dates, then resolves one comparable measurement. A correction can change what is known about March 18 without changing when the measurement happened. The fixture models scope. It has no authentication or durable store.

## Target local path

```mermaid
flowchart TD
  A["Note or attachment"] --> B["Local source and passages"]
  B --> C["SQLite journal"]
  D["Workspace and topic IDs"] --> E["Permitted subtree"]
  E --> F["Date and access filters"]
  C --> F
  F --> G["Eligible passage IDs"]
  G --> H["Corrections and conflicts"]
  H --> I["Report with source links"]
  H --> J["Unresolved evidence"]
```

Use a responsive TypeScript interface and one local service. Java is a candidate for the service. SQLite permits transactional writes and recursive topic queries without a separate graph server. Keep binary originals in a local attachment directory, indexed by stable source IDs. Validate the storage contract against the Python reference before choosing additional infrastructure.

## Data model decisions

| Object | Identity and rule | Example failure to catch |
| --- | --- | --- |
| Topic | Workspace and stable topic ID. Record dated aliases and moves. | A renamed topic loses its older entries |
| Source | Immutable original, recorded date and evidence reference | A report has no route back to the original |
| Passage | Source, range, own workspace and topic grants | A personal paragraph leaks through an otherwise eligible document |
| Observation | Event date, unit, workload, verification and optional correction link | A guess is presented as a verified improvement |
| Report | Filter snapshot and eligible passage references | Revoked evidence remains visible in a cached answer |

Apply workspace and passage permissions before ranking. Opening an excerpt must recheck access to the passage and separately to the original. A report may cite an allowed passage without exposing the rest of the file. A conflict stays visible until a dated correction resolves it.

## Proposed evaluation

- Compare exact source sets against the [acceptance fixture](START_HERE.md). Test direct and subtree queries, corrections, aliases and overlapping names. Require zero out-of-scope passages and exact equality with reviewed sets.
- Generate 100,000 fictional entries under 1,000 topics in two workspaces. Record tree depth, distribution, seed, database size and hardware. Run 100 mixed queries after warmup. Target p95 below 200 ms for the first 50 eligible IDs. Report cold starts and full-report generation separately.
- Simulate an interrupted attachment import, a restore and a revoked passage. Check that every reported claim opens its permitted source and that an unreadable file shows an explicit error.
- For future conversational retrieval, replay each question with equivalent manual filters. Different eligible sets are a release blocker even if the prose sounds plausible.

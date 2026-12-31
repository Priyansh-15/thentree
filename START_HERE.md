# Save a note under Export and find it from Reporting

[ThenTree](README.md) · [Architecture](ARCHITECTURE.md) · [Release plan](docs/ROADMAP.md)

**Next change** — Persist four fictional notes in a local journal and prove exactly which source IDs are eligible after restart. Keep Work and Personal projects with the same display name separate.

## Reproduce the reference answers

Run from the repository root with Python 3.10 or newer.

```sh
python3 -m unittest -v
python3 journal.py --topic B
python3 journal.py --topic B --as-of 2025-03-19
python3 journal.py --workspace Personal --topic P
```

The verified time changes from 124 seconds to 142 when viewed as of March 19. The Personal query returns E09 only. Keep this [reference model](journal.py) and [its tests](test_journal.py) available while changing storage.

## First pull request

1. Create `storage/001_topics.sql` for a local SQLite database. Give workspaces, topics, sources and passages stable IDs. Require the parent and child to belong to the same workspace. Reject cycles on moves.
2. Add a repository interface for saving a note and querying eligible passage IDs. Write the source and its first passage in one transaction. Keep event date and recorded date separate.
3. Add a local composer with workspace and topic selection, plus **Include descendants**. Reopen the database after each fixture setup. Compare IDs, not display labels.
4. Add an alias after renaming Reporting. Let a confirmed old label resolve to the original topic in the correct workspace. An ambiguous match asks for clarification.

### Acceptance fixture

Save notes `a`, `b`, `d`, `p` directly under Work A, Work B, Work D and Personal P. A is the parent of B and D. A and P are both named Reporting. Then save `c` under C, a child of B.

| Query | Before adding C | After adding C |
| --- | --- | --- |
| Work A, descendants | a, b, d | a, b, c, d |
| Work A, direct | a | a |
| Work B, descendants | b | b, c |
| Work B, direct | b | b |
| Personal P | p | p |
| Work with topic P | Empty | Empty |

**Exit** when the same sets survive restart and rename, an attempted A-under-B move leaves the tree unchanged and a simulated write failure leaves no orphaned passage. Next add local attachments, excerpt selection and backup as specified in [v0.1](docs/ROADMAP.md). Defer conversational search until manual filtering is reliable.

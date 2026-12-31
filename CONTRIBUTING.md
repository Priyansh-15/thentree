# Working on ThenTree

[First task](START_HERE.md) · [Design](ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md)

## Report a case

Describe a query where a source appears under the wrong topic or date. Include the workspace, direct or descendant scope, event date and knowledge cutoff.

## Reproduce the baseline

Use Python 3.10 or newer from the repository root. The example runs offline.

```sh
python3 -m unittest -v
python3 journal.py --topic B --as-of 2025-03-19
python3 journal.py --topic A --direct
```

## Review the change

Extend the [journal tests](test_journal.py) with a case that fails before the change. Use a tiny fictional tree with a sibling and a same-name topic in another workspace. List the exact IDs that belong in the answer and those that must stay hidden. Test the day before and after a correction.

Do not share personal notes, employer work, original documents or screenshots. Use synthetic passages. Reproduce attachment failures with generated samples.

## Participation

No open-source license has been selected. For now, please use issues for fictional reproductions and design feedback. Discuss reuse terms before submitting code.

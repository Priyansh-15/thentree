"""A fictional journal for exercising topic and historical evidence filters."""
import argparse
from dataclasses import dataclass
from datetime import date

# Stable ID -> (workspace, parent ID). Display labels never determine membership.
TOPICS = {"A": ("Work", None), "B": ("Work", "A"), "C": ("Work", "B"),
          "D": ("Work", "A"), "P": ("Personal", None)}


NOTES = {
    "E01": "Agreed on monthly reporting requirements.",
    "E02": "Chose a streaming export.",
    "E03": "Corrected quoting in CSV fields.",
    "E04": "Initial measurement of the 10,000-row export.",
    "E05": "Corrected E04 using page 2 of the run sheet.",
    "E06": "Approved a new invoice layout.",
    "E07": "Revisited monthly reports.",
    "E08": "Follow-up estimate for the same workload.",
    "E09": "Wrote a personal travel recap.",
}


@dataclass(frozen=True)
class Entry:
    id: str
    topic: str
    happened: date
    recorded: date
    seconds: int | None = None
    verified: bool = False
    corrects: str | None = None


ENTRIES = (
    Entry("E01", "A", date(2022, 1, 10), date(2022, 1, 10)),
    Entry("E02", "B", date(2023, 4, 5), date(2023, 4, 5)),
    Entry("E03", "C", date(2023, 5, 7), date(2023, 5, 7)),
    Entry("E04", "B", date(2025, 3, 18), date(2025, 3, 18), 142, True),
    Entry("E05", "B", date(2025, 3, 18), date(2025, 3, 21), 124, True, "E04"),
    Entry("E06", "D", date(2025, 3, 23), date(2025, 3, 23)),
    Entry("E07", "A", date(2026, 1, 10), date(2026, 1, 10)),
    Entry("E08", "B", date(2026, 2, 2), date(2026, 2, 2), 98, False),
    Entry("E09", "P", date(2026, 2, 3), date(2026, 2, 3)),
)


def sources(workspace, topic, *, direct=False, start=date.min, end=date.max, as_of=date.max):
    """Use inclusive calendar dates and a separate knowledge cutoff."""
    if start > end:
        raise ValueError("Date range is reversed")
    if topic not in TOPICS or TOPICS[topic][0] != workspace:
        return []
    scope = {topic}
    frontier = [topic]
    while frontier and not direct:
        parent = frontier.pop()
        for child, (space, ancestor) in TOPICS.items():
            if space == workspace and ancestor == parent and child not in scope:
                scope.add(child)
                frontier.append(child)
    return [e for e in ENTRIES if e.topic in scope and start <= e.happened <= end
            and e.recorded <= as_of]


def latest_export(entries):
    """One comparable measurement. In this fixture verification occurs on recording."""
    verified = [e for e in entries if e.verified and e.seconds is not None]
    replaced = {e.corrects for e in verified if e.corrects is not None}
    current = [e for e in verified if e.id not in replaced]
    if not current:
        return None
    newest = max(e.happened for e in current)
    candidates = [e for e in current if e.happened == newest]
    if len({e.seconds for e in candidates}) > 1:
        ids = ", ".join(sorted(e.id for e in candidates))
        raise ValueError(f"Conflicting verified measurements: {ids}")
    return max(candidates, key=lambda e: (e.recorded, e.id))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", choices=("Work", "Personal"), default="Work")
    parser.add_argument("--topic", choices=sorted(TOPICS), default="B")
    parser.add_argument("--direct", action="store_true", help="Omit descendants")
    parser.add_argument("--start", type=date.fromisoformat, default=date.min)
    parser.add_argument("--end", type=date.fromisoformat, default=date.max)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.max)
    args = parser.parse_args()
    try:
        entries = sources(args.workspace, args.topic, direct=args.direct,
                          start=args.start, end=args.end, as_of=args.as_of)
        result = latest_export(entries)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"{args.workspace} | {args.topic} | {len(entries)} sources")
    for e in entries:
        status = "verified" if e.verified else "estimate"
        value = "" if e.seconds is None else f" {e.seconds} s ({status})"
        print(f"{e.id}  {e.happened}  logged {e.recorded}  {NOTES[e.id]}{value}")
    if result:
        origin = f" correcting {result.corrects}" if result.corrects else ""
        print(f"Verified export: {result.seconds} s | {result.id}{origin}")
    else:
        print("No verified export in this selection.")


if __name__ == "__main__":
    main()

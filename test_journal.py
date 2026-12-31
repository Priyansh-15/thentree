from datetime import date
import unittest

from journal import latest_export, sources


def ids(topic, **options):
    return [e.id for e in sources("Work", topic, **options)]


class JournalTest(unittest.TestCase):
    def test_subtrees_do_not_leak_up_or_sideways(self):
        self.assertEqual(ids("A"), [f"E{i:02}" for i in range(1, 9)])
        self.assertEqual(ids("B"), ["E02", "E03", "E04", "E05", "E08"])
        self.assertEqual(ids("C"), ["E03"])

    def test_direct_only(self):
        self.assertEqual(ids("A", direct=True), ["E01", "E07"])
        self.assertEqual(ids("B", direct=True), ["E02", "E04", "E05", "E08"])

    def test_workspace(self):
        self.assertEqual(ids("P"), [])
        self.assertEqual(sources("Personal", "A"), [])
        self.assertEqual([e.id for e in sources("Personal", "P")], ["E09"])

    def test_range(self):
        period = dict(start=date(2025, 1, 1), end=date(2025, 12, 31))
        self.assertEqual(ids("A", **period), ["E04", "E05", "E06"])
        self.assertEqual(ids("A", direct=True, **period), [])

    def test_as_known_then(self):
        for cutoff, expected in [(date(2025, 3, 19), 142), (date(2025, 3, 21), 124),
                                 (date(2026, 2, 3), 124)]:
            result = latest_export(sources("Work", "B", as_of=cutoff))
            self.assertEqual(result.seconds, expected)
        self.assertIsNone(latest_export(sources("Work", "D")))

    def test_correction_is_bound_to_original_event_date(self):
        day = date(2025, 3, 18)
        self.assertEqual(ids("B", start=day, end=day), ["E04", "E05"])
        self.assertEqual(ids("B", start=day, end=day, as_of=day), ["E04"])
        with self.assertRaises(ValueError):
            sources("Work", "B", start=date(2025, 4, 1), end=day)

    def test_newer_event_beats_late_correction(self):
        from journal import Entry
        newer = Entry("X", "B", date(2025, 3, 20), date(2025, 3, 20), 110, True)
        self.assertEqual(latest_export(sources("Work", "B") + [newer]), newer)

    def test_unresolved_conflict(self):
        from journal import Entry
        competing = Entry("X", "B", date(2025, 3, 18), date(2025, 3, 22), 119, True)
        with self.assertRaisesRegex(ValueError, "E05, X"):
            latest_export(sources("Work", "B") + [competing])

    def test_correction_is_visible_on_its_recording_day_only_in_scope(self):
        day = date(2025, 3, 18)
        cutoff = dict(start=day, end=day, as_of=date(2025, 3, 21))
        for topic in ("A", "B"):
            result = latest_export(sources("Work", topic, **cutoff))
            self.assertEqual((result.id, result.seconds), ("E05", 124))
        self.assertEqual(ids("A", direct=True, **cutoff), [])
        self.assertEqual(ids("D", **cutoff), [])
        self.assertEqual(sources("Personal", "A", **cutoff), [])

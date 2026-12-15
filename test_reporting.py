import unittest
from reporting import report


def rows(times):
    return [dict(minute=t, station="Mesa", tvoc_ppm="5") for t in times]


class ReportTests(unittest.TestCase):
    def test_at_threshold(self):
        stats = report(rows(range(7)))["stations"]["Mesa"]
        self.assertEqual((stats["episodes"], stats["elevated_windows"]), (1, 3))

    def test_gap(self):
        stats = report(rows([*range(5), *range(6, 11)]))["stations"]["Mesa"]
        self.assertEqual((stats["missing_minutes"], stats["episodes"]), (1, 2))

    def test_invalid(self):
        for values in [[], rows([0, 0]), rows([-1])]:
            with self.assertRaises(ValueError):
                report(values)

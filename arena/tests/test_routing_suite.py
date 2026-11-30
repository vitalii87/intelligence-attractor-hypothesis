import unittest

from iah_arena.tasks.routing import DIAMOND, RoutingCase
from iah_arena.tasks.routing_suite import evaluate_suite


class RoutingSuiteTests(unittest.TestCase):
    def test_equal_routes_and_missing_unreachable_answer(self):
        suite = {"diamond": DIAMOND.as_dict(),
                 "disconnected": RoutingCase(2, (), 0, 1).as_dict()}
        left = evaluate_suite(suite, {"diamond": [0, 1, 3], "disconnected": None})
        right = evaluate_suite(suite, {"diamond": [0, 2, 3]})

        self.assertEqual(left["suite_sha256"], right["suite_sha256"])
        self.assertEqual(left["cases"]["diamond"]["quality"], 1)
        self.assertEqual(right["cases"]["diamond"]["quality"], 1)
        self.assertNotEqual(left["cases"]["diamond"]["answer"], right["cases"]["diamond"]["answer"])
        self.assertEqual(left["strata"]["unreachable"]["optimal"], 1)
        self.assertEqual(right["strata"]["unreachable"]["answered"], 0)
        self.assertFalse(right["cases"]["disconnected"]["valid"])
        self.assertIsNone(right["cases"]["disconnected"]["quality"])

    def test_suite_identity_tracks_case_contents_and_ignores_edge_order(self):
        case = DIAMOND.as_dict()
        original = evaluate_suite({"diamond": case}, {})["suite_sha256"]
        case["edges"].reverse()
        self.assertEqual(evaluate_suite({"diamond": case}, {})["suite_sha256"], original)
        case["edges"][0][2] += 1
        self.assertNotEqual(evaluate_suite({"diamond": case}, {})["suite_sha256"], original)

    def test_mismatched_answers_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown case IDs"):
            evaluate_suite({"diamond": DIAMOND.as_dict()}, {"typo": None})

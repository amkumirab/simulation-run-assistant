import tempfile
import unittest
from pathlib import Path

from simulation_assistant.wpt_receiver_comparison import receiver_comparisons
from simulation_assistant.wpt_stored_study import load_stored_study
from test_wpt_stored_study import BEST, COMMON, OWN, write_csv, write_study


class ReceiverComparisonTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.rows, self.common = write_study(self.folder)

    def test_orders_receivers_without_recomputing_the_pick_or_target(self):
        write_csv(self.folder / OWN, list(reversed(self.rows)))
        study = load_stored_study(self.folder)
        group, = receiver_comparisons(study)
        self.assertEqual((group.layout, group.pose, group.controls_from), ("control", "x_140", None))
        left, center, right = group.receivers
        self.assertEqual([row.receiver for row in group.receivers], ["RX-left", "RX-center", "RX-right"])
        self.assertTrue(left.offline_best)
        self.assertFalse(left.target_met)
        self.assertTrue(center.target_met)
        self.assertFalse(center.offline_best)
        self.assertEqual(right.status, "unavailable")
        self.assertIsNone(right.metrics[0])

    def test_common_controls_never_merge_with_each_other_or_own_tuning(self):
        self.common[0]["load_W"] = 25.0
        self.common[3]["load_W"] = 40.0
        write_csv(self.folder / COMMON, self.common)
        study = load_stored_study(self.folder)
        control, overlap = receiver_comparisons(study, common=True)
        self.assertEqual(control.controls_from, "control")
        self.assertEqual(overlap.controls_from, "overlap")
        self.assertEqual(control.receivers[0].metrics[0], 25.0)
        self.assertEqual(overlap.receivers[0].metrics[0], 40.0)
        self.assertEqual(receiver_comparisons(study)[0].receivers[0].metrics[0], 1.25)

    def test_missing_receiver_remains_a_gap_not_another_tuning_mode(self):
        write_csv(self.folder / OWN, self.rows[:2])
        study = load_stored_study(self.folder)
        group, = receiver_comparisons(study)
        self.assertIsNone(group.receivers[2])
        self.assertIsNotNone(receiver_comparisons(study, common=True)[0].receivers[2])

    def test_layouts_at_same_pose_are_separate_and_missing_common_stays_empty(self):
        overlap = [dict(row, layout="overlap", offline_best=row["receiver"] == "RX-center")
                   for row in self.rows]
        write_csv(self.folder / OWN, self.rows + overlap)
        write_csv(self.folder / BEST, [self.rows[0], overlap[1]])
        (self.folder / COMMON).unlink()
        study = load_stored_study(self.folder)
        groups = receiver_comparisons(study)
        self.assertEqual([group.layout for group in groups], ["control", "overlap"])
        self.assertTrue(groups[0].receivers[0].offline_best)
        self.assertTrue(groups[1].receivers[1].offline_best)
        self.assertEqual(receiver_comparisons(study, common=True), ())

import unittest
from study import BLOCKS, predict, errors, profit, expected, compare


class Planning(unittest.TestCase):
    def test_first_moving_average(self):
        self.assertAlmostEqual(predict(BLOCKS["2022-01"][:6])["ma6"], 7455.16666667)

    def test_gap_resets_level(self):
        self.assertEqual(set(errors({"a": [1]*7, "b": [100]*7}).values()), {0})

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            predict([1]*5)
        with self.assertRaises(ValueError):
            errors({"a": [1]*6+[0]})
        with self.assertRaises(ValueError):
            profit(7800, -1)

    def test_sold_out_and_salvage(self):
        self.assertEqual(profit(7800, 9000), 56000)
        self.assertEqual(profit(12000, 5000), -350000)
        self.assertEqual(profit(12000, 12000), 140000)

    def test_optimum_at_breakpoint(self):
        self.assertEqual(max(range(16001), key=expected), 9000)

    def test_repeatability(self):
        self.assertEqual(compare(500), compare(500))

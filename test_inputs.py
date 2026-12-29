import unittest


class InputChecks(unittest.TestCase):
    def test_no_forecast_dates(self):
        from study import errors
        with self.assertRaisesRegex(ValueError, "seven"):
            errors({"short": [1]*6})

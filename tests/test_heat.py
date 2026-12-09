import unittest
import numpy as np
from heat import simulate


class HeatTests(unittest.TestCase):
    def setUp(self):
        self.config = dict(grid_size=5, alpha=0.1, dx=0.1, dt=0.01,
                           steps=1, ambient_temperature=20.0,
                           hot_temperature=100.0)

    def test_one_step(self):
        result = simulate(self.config)
        self.assertAlmostEqual(result[2, 2], 68.0)
        self.assertAlmostEqual(result[2, 1], 28.0)
        self.assertAlmostEqual(result[1, 2], 28.0)
        self.assertAlmostEqual(result[1, 1], 20.0)

    def test_fixed_boundary(self):
        self.config["steps"] = 30
        result = simulate(self.config)
        np.testing.assert_allclose(result[[0, -1], :], 20.0)
        np.testing.assert_allclose(result[:, [0, -1]], 20.0)

    def test_unstable_time_step(self):
        self.config["dt"] = 0.1
        with self.assertRaises(ValueError):
            simulate(self.config)
            
    def test_invalid_config(self):
        invalid_values = [
            ("grid_size", 2),
            ("grid_size", 4),
            ("grid_size", 5.5),
            ("grid_size", True),
            ("steps", -1),
            ("steps", 1.5),
            ("steps", True),
            ("alpha", 0),
            ("alpha", True),
            ("alpha", "0.1"),
            ("alpha", float("nan")),
            ("dx", 0),
            ("dx", float("inf")),
            ("dx", 1e-200),
            ("dt", -0.01),
            ("ambient_temperature", float("nan")),
            ("hot_temperature", float("inf")),
        ]

        for key, value in invalid_values:
            with self.subTest(key=key, value=value):
                config = self.config.copy()
                config[key] = value

                with self.assertRaises(ValueError):
                    simulate(config)

    def test_missing_config_fields(self):
        for key in self.config:
            with self.subTest(key=key):
                config = self.config.copy()
                del config[key]

                with self.assertRaises(ValueError):
                    simulate(config)

    def test_invalid_config_structure(self):
        for config in ([], None, "invalid", 42):
            with self.subTest(config=config):
                with self.assertRaises(ValueError):
                    simulate(config)


if __name__ == "__main__":
    unittest.main()

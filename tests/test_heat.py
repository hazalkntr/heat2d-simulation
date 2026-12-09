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


if __name__ == "__main__":
    unittest.main()

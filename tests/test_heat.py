import unittest
import numpy as np
from heat import simulate, save_results
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


class HeatTests(unittest.TestCase):
    def setUp(self):
        self.config = dict(grid_size=5, alpha=0.1, dx=0.1, dt=0.01,
                           steps=1, ambient_temperature=20.0,
                           hot_temperature=100.0)

    def test_one_step(self):
        expected = np.full((5, 5), 20.0)

        expected[2, 2] = 68.0
        expected[1, 2] = 28.0
        expected[3, 2] = 28.0
        expected[2, 1] = 28.0
        expected[2, 3] = 28.0

        result = simulate(self.config)

        np.testing.assert_allclose(result, expected)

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
       
    def test_cli_errors(self):
        script = Path(__file__).resolve().parents[1] / "heat.py"

        with TemporaryDirectory() as directory:
            directory = Path(directory)

            malformed = directory / "malformed.json"
            malformed.write_text("{invalid json", encoding="utf-8")

            missing = directory / "missing.json"
            invalid_config = directory / "invalid.json"
            invalid_config.write_text("{}", encoding="utf-8")

            for input_file in (malformed, missing, invalid_config):
                with self.subTest(input_file=input_file):
                    result = subprocess.run(
                        [
                            sys.executable,
                            str(script),
                            "--input",
                            str(input_file),
                            "--output",
                            str(directory / "output"),
                        ],
                        capture_output=True,
                        text=True,
                    )

                    self.assertEqual(result.returncode, 1)
                    self.assertIn("Error:", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)

    def test_two_steps(self):
        self.config["steps"] = 2

        expected = np.array([
            [20.0, 20.0, 20.0, 20.0, 20.0],
            [20.0, 21.6, 29.6, 21.6, 20.0],
            [20.0, 29.6, 52.0, 29.6, 20.0],
            [20.0, 21.6, 29.6, 21.6, 20.0],
            [20.0, 20.0, 20.0, 20.0, 20.0],
        ])

        np.testing.assert_allclose(
            simulate(self.config), expected
        )

    def test_initial_condition(self):
        self.config["steps"] = 0

        expected = np.full((5, 5), 20.0)
        expected[2, 2] = 100.0

        np.testing.assert_allclose(
            simulate(self.config), expected
        )

    def test_uniform_temperature(self):
        self.config["hot_temperature"] = 20.0
        self.config["steps"] = 100

        result = simulate(self.config)

        np.testing.assert_allclose(result, 20.0)

    def test_temperature_bounds(self):
        self.config["steps"] = 100

        result = simulate(self.config)

        self.assertGreaterEqual(
            result.min(), 20.0 - 1e-10
        )
        self.assertLessEqual(
            result.max(), 100.0 + 1e-10
        )

    def test_stability_limit(self):
        self.config.update(
            alpha=1.0,
            dx=1.0,
            dt=0.25,
        )

        result = simulate(self.config)

        self.assertTrue(np.isfinite(result).all())
        self.assertAlmostEqual(result[2, 2], 20.0)

    def test_minimum_grid_size(self):
        self.config["grid_size"] = 3

        result = simulate(self.config)

        self.assertEqual(result.shape, (3, 3))
        self.assertAlmostEqual(result[1, 1], 68.0)
        
    def test_save_results(self):
        temperature = simulate(self.config)

        with TemporaryDirectory() as directory:
            output = Path(directory) / "results"

            save_results(temperature, output)

            csv_file = output / "temperature.csv"
            png_file = output / "temperature.png"

            self.assertTrue(csv_file.is_file())
            self.assertTrue(png_file.is_file())
            self.assertGreater(png_file.stat().st_size, 0)

            saved = np.loadtxt(csv_file, delimiter=",")

            np.testing.assert_allclose(saved, temperature)

            with png_file.open("rb") as file:
                self.assertEqual(
                    file.read(8), b"\x89PNG\r\n\x1a\n"
                )


if __name__ == "__main__":
    unittest.main()

"""Explicit finite-difference simulation of heat diffusion on a square grid."""
import argparse
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def simulate(config):
    """Return final temperature array; outer edges stay at ambient temperature."""

    if not isinstance(config, dict):
        raise ValueError("Configuration must be a JSON object")

    required = {
        "grid_size", "alpha", "dx", "dt", "steps",
        "ambient_temperature", "hot_temperature",
    }

    missing = required - config.keys()
    if missing:
        raise ValueError(
            f"Missing configuration fields: {', '.join(sorted(missing))}"
        )

    n = config["grid_size"]
    steps = config["steps"]

    if type(n) is not int or n < 3 or n % 2 == 0:
        raise ValueError("grid_size must be an odd integer of at least 3")

    if type(steps) is not int or steps < 0:
        raise ValueError("steps must be a non-negative integer")

    for name in (
        "alpha", "dx", "dt",
        "ambient_temperature", "hot_temperature",
    ):
        value = config[name]

        if type(value) not in (int, float):
            raise ValueError(f"{name} must be a finite number")

        try:
            finite = math.isfinite(value)
        except OverflowError:
            finite = False

        if not finite:
            raise ValueError(f"{name} must be a finite number")

    alpha = float(config["alpha"])
    dx = float(config["dx"])
    dt = float(config["dt"])
    ambient = float(config["ambient_temperature"])
    hot = float(config["hot_temperature"])

    if alpha <= 0 or dx <= 0 or dt <= 0:
        raise ValueError("alpha, dx and dt must be positive")

    try:
        # Diffusion number for a uniform square grid.
        r = alpha * dt / dx**2
    except (ZeroDivisionError, OverflowError) as exc:
        raise ValueError(
            "Physical parameters exceed supported numerical ranges"
        ) from exc

    if not math.isfinite(r) or r <= 0:
        raise ValueError("Diffusion number must be positive and finite")

    if r > 0.25:
        max_dt = (dx**2 / alpha) * 0.25
        raise ValueError(
            f"Unstable time step: r={r:.6g} exceeds 0.25. "
            f"Choose dt <= {max_dt:.6g}."
        )

    temperature = np.full((n, n), ambient, dtype=float)
    temperature[n // 2, n // 2] = hot

    # Explicit FTCS update using the five-point Laplacian.
    # Only interior points are updated; boundaries remain fixed.
    for _ in range(steps):
        # Use temperatures from the previous time step.
        previous = temperature.copy()
        temperature[1:-1, 1:-1] = previous[1:-1, 1:-1] + r * (
            previous[2:, 1:-1] + previous[:-2, 1:-1]
            + previous[1:-1, 2:] + previous[1:-1, :-2]
            - 4 * previous[1:-1, 1:-1]
        )

    return temperature


def save_results(temperature, output_dir):
    """Save the final grid as CSV and PNG."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    np.savetxt(output_dir / "temperature.csv", temperature, delimiter=",")
    fig, ax = plt.subplots()
    image = ax.imshow(temperature, origin="lower", cmap="inferno")
    fig.colorbar(image, ax=ax, label="Temperature (°C)")
    ax.set(xlabel="Grid column", ylabel="Grid row", title="Final temperature")
    fig.savefig(output_dir / "temperature.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    try:
        with args.input.open(encoding="utf-8") as file:
            config = json.load(file)

        temperature = simulate(config)
        save_results(temperature, args.output)

    except (OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")

    print(f"Results saved to {args.output}")
    print(f"Maximum temperature: {temperature.max():.4f} °C")


if __name__ == "__main__":
    main()

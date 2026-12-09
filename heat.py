"""Explicit finite-difference simulation of heat diffusion on a square grid."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def simulate(config):
    """Return final temperature array; outer edges stay at ambient temperature."""
    n = config["grid_size"]
    alpha = config["alpha"]
    dx = config["dx"]
    dt = config["dt"]
    steps = config["steps"]
    ambient = config["ambient_temperature"]
    hot = config["hot_temperature"]

    if n < 3 or steps < 0 or alpha <= 0 or dx <= 0 or dt <= 0:
        raise ValueError("Invalid grid size, steps or physical parameters")
    r = alpha * dt / dx**2
    if r > 0.25:
        raise ValueError("Unstable time step: alpha * dt / dx**2 must be <= 0.25")

    temperature = np.full((n, n), ambient, dtype=float)
    temperature[n // 2, n // 2] = hot

    for _ in range(steps):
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
    with args.input.open(encoding="utf-8") as file:
        config = json.load(file)
    temperature = simulate(config)
    save_results(temperature, args.output)
    print(f"Results saved to {args.output}")
    print(f"Maximum temperature: {temperature.max():.4f} °C")


if __name__ == "__main__":
    main()

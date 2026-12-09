# 2D Heat Diffusion

A small Python application for the explicit finite-difference solution of the
2D heat equation on a square uniform grid. The grid starts at ambient temperature
except for a single hot central cell. The edges remain at ambient temperature.
There is no continuous heat source.

## Run with Docker (Windows PowerShell)

From the repository root, with Docker Desktop running:

```powershell
docker build -t heat2d .
New-Item -ItemType Directory -Force output
docker run --rm --mount "type=bind,source=$($PWD.Path)/input,target=/input,readonly" --mount "type=bind,source=$($PWD.Path)/output,target=/output" heat2d
```

The input is `input/config.json`. Outputs are `output/temperature.csv` (rows and
columns of temperatures in degrees Celsius) and `output/temperature.png`.

## Configuration

| Key | Meaning |
| --- | --- |
| grid_size | Number of grid points along each axis (at least 3) |
| alpha | Thermal diffusivity (m²/s) |
| dx | Grid spacing in both directions (m) |
| dt | Time step (s) |
| steps | Number of time steps |
| ambient_temperature | Initial and fixed boundary temperature (°C) |
| hot_temperature | Initial center temperature (°C) |

For this explicit scheme, `alpha * dt / dx**2 <= 0.25` is required. The simulated
time is `steps * dt`. The output grid spans `(grid_size - 1) * dx` in each direction.

## Tests

```powershell
docker run --rm --entrypoint python heat2d -m unittest discover -s tests -v
```

The tests check a hand-calculated one-step update, fixed boundary values and
rejection of unstable time steps.

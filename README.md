# 2D Heat Diffusion

A small Python application for solving the 2D heat equation
on a uniform square grid using an explicit finite difference
method.

The grid starts at ambient temperature except for a single
hot central point. The outer boundaries remain at ambient
temperature. There is no continuous heat source.

## Numerical Method

The solver uses the explicit Forward Time Centered Space
(FTCS) method with a five-point Laplacian.

The method is first-order accurate in time and second-order
accurate in space for sufficiently smooth solutions.

Thermal diffusivity is constant, and fixed-temperature
(Dirichlet) boundary conditions are applied.

The stability condition is:

`0 < alpha * dt / dx**2 <= 0.25`

## Run with Docker

Docker must be running. Execute the following commands
from the repository root.

The input directory must be mounted because the Docker
image does not contain a default configuration file.

### Windows PowerShell

```powershell
docker build -t heat2d .
New-Item -ItemType Directory -Force output
docker run --rm --mount "type=bind,source=$($PWD.Path)/input,target=/input,readonly" --mount "type=bind,source=$($PWD.Path)/output,target=/output" heat2d
```

### Linux/macOS

```bash
docker build -t heat2d .
mkdir -p output

docker run --rm \
  --mount "type=bind,source=$(pwd)/input,target=/input,readonly" \
  --mount "type=bind,source=$(pwd)/output,target=/output" \
  heat2d
```

## Configuration

The simulation parameters are provided in `input/config.json`.

| Key | Meaning | Restrictions |
| --- | --- | --- |
| grid_size | Grid points along each axis | Odd integer, at least 3 |
| alpha | Thermal diffusivity (m²/s) | Positive and finite |
| dx | Grid spacing (m) | Positive and finite |
| dt | Time step (s) | Positive and finite |
| steps | Number of time steps | Non-negative integer |
| ambient_temperature | Initial and fixed boundary temperature (°C) | Finite |
| hot_temperature | Initial center temperature (°C) | Finite |

Odd grid sizes are required to ensure that the initial
heated point is located at the geometric center.

Setting `steps` to zero returns the initial temperature field.

The total simulated time is `steps * dt`.

The physical domain spans `(grid_size - 1) * dx` in each direction.

Extremely large or small physical parameters may exceed
supported floating-point ranges.

Invalid configurations and expected file errors are reported
with an error message and a nonzero exit code.

## Output

The application generates two files in the mounted
output directory:

- `temperature.csv`: Final temperature distribution in °C.
- `temperature.png`: Heatmap of the final temperature distribution.

## Tests

Build the image and run the test suite:

```bash
docker build -t heat2d .
docker run --rm --entrypoint python heat2d -m unittest discover -s tests -v
```

The tests cover numerical regression, initial and boundary
conditions, numerical stability, invalid configurations,
command-line error handling and output generation.

## Generative AI Usage

The development process and automated review are documented
in [AI_USAGE.md](AI_USAGE.md).
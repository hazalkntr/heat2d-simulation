# Generative AI Usage

## Initial Implementation

**Tool:** ChatGPT (GPT-6.2), web-based chat

**AI intensity level:** Chat-based assistance

### Prompt

I provided the instructions of overview and generating the code parts from the exercise's github link:

https://github.com/Simulation-Software-Engineering/Lecture-Material/blob/main/04_documentation/reviewing_exercise.md

I asked for assistance with completing the code generation for option A, 2d heat equation:

> I am working on an assignment, and need to generate code for an application to solve 2d heat equation.
>
> implement the running application including docker, input file reading, and output file generation.

The exercise instructions of generation part were included in the prompt.

### Generated Implementation

Based on my previous experience with heat diffusion simulations, ChatGPT suggested I would use my previous knowledge implementations for this exercise.

ChatGPT generated the initial implementation. including:

- A 2D heat equation solver using an explicit finite difference method with fixed-temperature boundary conditions.
- A JSON configuration file for simulation parameters.
- CSV and PNG output generation.
- A Dockerfile and dependency definitions.
- Unit tests for numerical correctness and stability.
- Project documentation.

## Verification

I verified the generated implementation locally on my Windows pc using Docker Desktop.

- The Docker image was built successfully.
- The application successfully read the JSON input file and executed the simulation.
- Both output files (`temperature.csv` and `temperature.png`) were generated successfully.
- All three initial unit tests passed.

## Automated Review

## Automated Review

**Tool:** ChatGPT, in a separate conversation from the initial implementation.

**Review date:** December 9, 2026.

The initial source code, Dockerfile, configuration file, dependencies, README and unit tests were provided for an independent review.

### Review Prompt

> Act as an independent software reviewer for a small scientific simulation application.
>
> Review the attached implementation of a 2D heat equation solver in Python, including the Dockerfile, configuration file, dependencies, README and unit tests.
>
> Evaluate numerical correctness, finite difference discretization, numerical stability, boundary and initial conditions, input validation, edge cases, code readability, maintainability, Docker configuration, reproducibility, documentation, usability and test coverage.
>
> Identify concrete issues rather than suggesting unnecessary complexity. For each issue, provide the affected file and function, the problem, its significance, severity and a proposed correction.
>
> Distinguish between actual bugs, potential problems and optional improvements. Do not rewrite the entire application.

### Review Summary

The reviewer confirmed that the finite difference discretization, stability condition and fixed boundary treatment were mathematically correct.

All three original unit tests passed in the review environment, and the application generated both expected output files. However, the reviewer could not independently execute Docker.

The review identified 17 findings, primarily related to input validation, error handling, test coverage, documentation and reproducibility.

The reviewer recommended minor revisions without changing the underlying numerical algorithm.

### Response to Review Findings

| ID | Feedback | Decision |
|---|---|---|
| 1 | Non-finite values accepted | Added finite-value validation. |
| 2 | Stability error lacks guidance | Added the calculated diffusion number and maximum suggested time step. |
| 3 | Even grids have no unique center | Restricted grid sizes to odd integers. |
| 4 | Missing integer validation | Added strict type and range checks for grid size and steps. |
| 5 | Missing configuration fields | Added configuration structure and required-field validation. |
| 6 | Unhandled CLI errors | Added concise error messages and nonzero exit codes. |
| 7 | Arithmetic failures for extreme inputs | Added arithmetic error handling and diffusion number validation. |
| 8 | Limited numerical comments | Added comments explaining the FTCS update and boundary treatment. |
| 9 | Incomplete dependency pinning | Deferred full environment pinning; direct dependencies are already pinned. |
| 10 | No bundled default input | Documented the mandatory input mount rather than bundling configuration data. |
| 11 | Windows-only instructions | Added Linux/macOS Docker commands. |
| 12 | Limited numerical documentation | Documented the FTCS method, assumptions and parameter restrictions. |
| 13 | Limited numerical regression tests | Extended one-step testing and added a full-grid two-step test. |
| 14 | Missing numerical property tests | Added initial-condition, uniform-temperature, bounds, minimum-grid and stability-limit tests. |
| 15 | Missing invalid-input tests | Added configuration validation tests. |
| 16 | Missing output tests | Added CSV and PNG generation tests. |
| 17 | No automated repository checks | Added a GitHub Actions workflow for Docker builds, tests and simulation execution. |

### Review Decisions

The original numerical algorithm was retained because the review did not identify a defect in the discretization.

Odd grid sizes were selected to preserve a unique geometrically centered heated point.

Full transitive dependency and base-image pinning was deferred to keep the project scope small. This remains a possible reproducibility improvement.

The review feedback was evaluated with further assistance from ChatGPT and addressed through separate commits. The changes were organized by functionality rather than applying every suggestion individually.

### Additional AI Assistance

After receiving the independent review, I provided the review findings to the original ChatGPT conversation and requested assistance with evaluating and organizing the proposed corrections into logical commits.

ChatGPT helped prepare the validation changes, error handling, additional tests, updated documentation and CI workflow. The proposed changes were reviewed and tested locally before submission.
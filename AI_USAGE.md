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

The independent automated review, including the tool, prompts, feedback and corresponding changes, will be documented in this section after the initial implementation is submitted as a pull request.
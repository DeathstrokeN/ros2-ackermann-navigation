# Architecture

This project is split into three layers:

1. **Simulation**: a C++ kinematic bicycle model
2. **Navigation**: Nav2 planner/controller configuration
3. **Mission**: a Python node sending a sequence of goals

## Selected stack

- **Planner**: Smac Planner Hybrid-A*
- **Controller**: Regulated Pure Pursuit

This is a good fit for a car-like robot because the planner produces drivable paths and the controller tracks them smoothly.

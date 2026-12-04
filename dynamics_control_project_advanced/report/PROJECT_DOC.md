# Dynamics & Control Learning Project

## Project Description

The **Dynamics & Control Learning Project** is a hands-on Python framework designed to explore classical mechanics, control theory, state estimation and numerical simulation.

### Overview

- **Physical systems**: mass-spring-damper, pendulum, cart-pole
- **Modelling**: Lagrangian equations of motion (SymPy), numerical linearization
- **Controllers**: PID (anti-windup) and LQR behind a common `Controller` interface
- **Estimators**: Kalman filter and extended Kalman filter
- **Simulation**: RK4 / Euler integration with noise, disturbances and observers
- **Visualization**: plots, animations and interactive gain tuners
- **Report generation**: PDF reports with plots

### Purpose

1. Teach Python programming: classes, modules, ABCs, dataclasses
2. Introduce control theory: PID, LQR, linearization, feedback, system response
3. Introduce state estimation: KF and EKF from noisy partial measurements
4. Practice simulation: Euler/RK4 integration, history collection
5. Visualize & report results: plots, animations, PDF

### Target Audience

- Beginner to intermediate Python programmers
- Engineering students (mechanical, electrical, aerospace)
- Researchers/hobbyists testing control strategies

### Required Knowledge

- Python programming (functions, classes, modules)
- NumPy
- Mechanics & dynamics
- Control systems basics
- Optional: LaTeX

### Learning Outcomes

- Implement new systems, controllers and estimators
- Design LQR controllers from linearized models
- Simulate & visualize behavior
- Analyze system response
- Generate professional reports

### Project Structure

```
core/          # Integrators, numerical linearization, Lagrangian physics engine
systems/       # Mass-spring-damper, pendulum, cart-pole
controllers/   # Controller base class, PID, LQR
estimators/    # Kalman filter, extended Kalman filter
simulation/    # Simulator, plotting, animations
examples/      # Runnable example scripts
gui/           # Interactive PID / LQR tuner (Matplotlib sliders)
report/        # LaTeX helpers + generated PDFs and plots
tests/         # pytest test-suite
requirements.txt
README.md
```

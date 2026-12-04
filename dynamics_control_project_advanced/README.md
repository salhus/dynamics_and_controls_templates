# Dynamics & Control Project (Advanced)

Research-lab style project including:
- Mass-spring-damper, pendulum and cart-pole models
- Lagrangian physics engine (SymPy) and numerical linearization
- PID (with anti-windup) and LQR controllers behind a common `Controller` interface
- Kalman filter and extended Kalman filter
- RK4 / Euler simulation with noise, disturbances and observers in the loop
- Plots, pendulum / cart-pole animations and an interactive PID / LQR tuner
- LaTeX PDF report generation
- Examples and a pytest suite

## Setup

All commands are run from this folder (`dynamics_control_project_advanced`).

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

PDF reports additionally need `pdflatex`
(e.g. `sudo apt install texlive-latex-recommended texlive-latex-extra`).
Without it, the scripts still write the `.tex` source and say that the PDF step was skipped.

## Examples

```bash
python3 -m examples.run_mass_spring      # PID + Kalman filter on a noisy position sensor
python3 -m examples.run_pendulum         # PID holds 45 deg, EKF from noisy angle, animation
python3 -m examples.run_cart_pole        # LQR balances the pole upright
python3 -m examples.run_cart_pole_full   # LQR balance + move cart, animation, PDF report
python3 -m gui.pid_lqr_tuner             # sliders: PID gains on the mass-spring-damper
python3 -m gui.pid_lqr_tuner --mode lqr  # sliders: LQR weights on the cart-pole
python3 -m report.generate_report        # mass-spring PDF report
python3 generate_description_and_docs.py # report/PROJECT_DOC.{pdf,md}
python3 generate_pdf_docs.py             # report/USAGE_DOC.pdf
```

The example scripts also accept `--no-show` (headless) and can be run as plain
files, e.g. `python3 examples/run_cart_pole.py`.

## Conventions

- Systems implement `dynamics(t, state, u) -> state_dot`.
- Controllers subclass `controllers.base.Controller` and implement
  `control(t, state, reference, dt)`. `PID` regulates `state[state_index]`;
  `LQRController` regulates the full state (`LQRController.from_system(...)`
  linearizes the plant for you).
- Observers implement `predict(u, dt)` and `update(y)`.
- `Simulator.run(...)` returns a dict of numpy arrays (`t`, `state`, `u`, `y`,
  `reference`, plus `x_hat` with an observer). Index 0 is the initial condition.
- Pendulum: `theta = 0` hangs down. Cart-pole: `theta = 0` points up.

## Tests

```bash
python3 -m pytest tests/
```

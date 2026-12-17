Two dynamics & control template projects:

- `dynamics_control_project_simple` - PID control of a mass-spring-damper.
  From this (repository root) folder run:

      python -m dynamics_control_project_simple.run_simulation

- `dynamics_control_project_advanced` - systems, PID/LQR, Kalman/EKF, animations,
  GUI tuner and PDF reports. See its [README](dynamics_control_project_advanced/README.md);
  its commands are run from inside that folder.

- `wec_simulator` - Jupyter notebooks and browser GUIs: wave energy converter as a mass-spring-damper.
  - Part 1 is a simple single-frequency introduction (time response, RAO, M/C/K studies).
  - Part 2 covers realistic power in irregular seas and inverse design. See its [README](wec_simulator/README.md).
  - Both are also available as standalone, offline HTML GUIs (double-click to run, no install): [wec_simulator/gui](wec_simulator/gui/README.md).

"""Pendulum: hold at 45 deg with PID, using an EKF that only sees a noisy angle.

Run from the project folder:  python -m examples.run_pendulum [--no-show]
"""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import numpy as np  # noqa: E402

from controllers.pid import PID  # noqa: E402
from estimators.ekf import EKF  # noqa: E402
from simulation.animation_3d import animate_pendulum  # noqa: E402
from simulation.plotting import plot_history  # noqa: E402
from simulation.simulator import Simulator  # noqa: E402
from systems.pendulum import Pendulum  # noqa: E402


def run_pendulum(theta_ref=np.pi/4, tf=6.0, dt=0.001, noise_std=0.01, seed=0):
    system = Pendulum(m=1.0, l=1.0, g=9.81, b=0.1)
    controller = PID(kp=60.0, ki=80.0, kd=10.0, u_min=-20.0, u_max=20.0)

    def h(x):
        return x[:1]

    ekf = EKF(system.dynamics, h, x0=[0.0, 0.0], P0=np.eye(2) * 1e-2,
              Q=np.diag([1e-8, 1e-5]), R=[[noise_std**2]])
    rng = np.random.default_rng(seed)
    sim = Simulator(system, controller, observer=ekf)
    return sim.run(x0=[0.0, 0.0], dt=dt, tf=tf, reference=theta_ref,
                   measurement=h, noise=lambda t: rng.normal(0.0, noise_std, 1),
                   use_estimate=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-show", action="store_true", help="don't open plot/animation windows")
    args = parser.parse_args(argv)

    history = run_pendulum()
    print("Final state [theta, theta_dot]:", history["state"][-1])
    print("Final estimate                :", history["x_hat"][-1])
    plot_history(history, title="Pendulum: PID + EKF", state_names=Pendulum.state_names,
                 reference_index=0, show=not args.no_show)
    if not args.no_show:
        animate_pendulum(history, l=1.0)
    return history


if __name__ == "__main__":
    main()

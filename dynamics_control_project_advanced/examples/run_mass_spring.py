"""Mass-spring-damper: PID position control with a Kalman filter on a noisy sensor.

Run from the project folder:  python -m examples.run_mass_spring [--no-show]
"""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import numpy as np  # noqa: E402

from controllers.pid import PID  # noqa: E402
from estimators.kalman import KalmanFilter  # noqa: E402
from simulation.plotting import plot_history  # noqa: E402
from simulation.simulator import Simulator  # noqa: E402
from systems.mass_spring_damper import MassSpringDamper  # noqa: E402


def run_mass_spring(kp=40.0, ki=40.0, kd=10.0, reference=1.0, tf=5.0, dt=0.001,
                    noise_std=0.0, seed=0):
    """Simulate a PID-controlled mass-spring-damper and return the history.

    With ``noise_std > 0`` only a noisy position is measured; a Kalman filter
    estimates [x, x_dot] and the PID acts on the estimate.
    """
    system = MassSpringDamper(m=1.0, k=10.0, c=1.0)
    controller = PID(kp=kp, ki=ki, kd=kd)

    if noise_std <= 0:
        return Simulator(system, controller).run(x0=[0.0, 0.0], dt=dt, tf=tf, reference=reference)

    A, B = system.linear_model()
    C = np.array([[1.0, 0.0]])
    kf = KalmanFilter.from_continuous(
        A, B, C, Q=np.diag([1e-8, 1e-6]), R=[[noise_std**2]],
        P0=np.eye(2) * 1e-2, x0=np.zeros(2), dt=dt)
    rng = np.random.default_rng(seed)
    sim = Simulator(system, controller, observer=kf)
    return sim.run(x0=[0.0, 0.0], dt=dt, tf=tf, reference=reference,
                   measurement=lambda x: x[:1],
                   noise=lambda t: rng.normal(0.0, noise_std, 1),
                   use_estimate=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-show", action="store_true", help="don't open plot windows")
    args = parser.parse_args(argv)

    history = run_mass_spring(noise_std=0.02)
    print("Final state [x, x_dot]:", history["state"][-1])
    print("Final estimate        :", history["x_hat"][-1])
    plot_history(history, title="Mass-Spring-Damper: PID + Kalman filter",
                 state_names=MassSpringDamper.state_names, reference_index=0,
                 show=not args.no_show)
    return history


if __name__ == "__main__":
    main()

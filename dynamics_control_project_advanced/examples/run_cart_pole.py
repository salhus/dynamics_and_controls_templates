"""Cart-pole: balance the pole upright with LQR designed on the linearized model.

Run from the project folder:  python -m examples.run_cart_pole [--no-show]
"""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import numpy as np  # noqa: E402

from controllers.lqr import LQRController  # noqa: E402
from simulation.plotting import plot_history  # noqa: E402
from simulation.simulator import Simulator  # noqa: E402
from systems.cart_pole import CartPole  # noqa: E402

Q_DEFAULT = np.diag([10.0, 1.0, 100.0, 1.0])
R_DEFAULT = np.array([[0.1]])


def run_cart_pole(x0=(0.0, 0.0, 0.2, 0.0), Q=Q_DEFAULT, R=R_DEFAULT, tf=5.0, dt=0.001,
                  reference=None):
    """Return (system, controller, history) for an LQR-balanced cart-pole.

    ``reference`` is the desired full state, e.g. [1, 0, 0, 0] to move the cart
    to x = 1 m while balancing.
    """
    system = CartPole(m_cart=1.0, m_pole=0.1, l=0.5, g=9.81)
    controller = LQRController.from_system(system, CartPole.upright_equilibrium(), Q, R)
    ref = np.zeros(4) if reference is None else np.asarray(reference, dtype=float)
    history = Simulator(system, controller).run(x0=list(x0), dt=dt, tf=tf, reference=ref)
    return system, controller, history


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-show", action="store_true", help="don't open plot windows")
    args = parser.parse_args(argv)

    system, controller, history = run_cart_pole()
    print("LQR gain K:", np.round(controller.K, 3))
    print("Closed-loop poles:", np.round(controller.closed_loop_poles, 3))
    print("Final state [x, x_dot, theta, theta_dot]:", np.round(history["state"][-1], 5))
    plot_history(history, title="Cart-Pole: LQR", state_names=CartPole.state_names,
                 show=not args.no_show)
    return history


if __name__ == "__main__":
    main()

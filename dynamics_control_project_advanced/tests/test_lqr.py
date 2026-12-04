import numpy as np

from controllers.lqr import LQRController
from core.linearize import linearize
from simulation.simulator import Simulator
from systems.cart_pole import CartPole


def test_linearized_cart_pole_is_open_loop_unstable():
    A, _ = linearize(CartPole().dynamics, np.zeros(4))
    assert np.max(np.linalg.eigvals(A).real) > 0


def test_lqr_balances_cart_pole():
    system = CartPole()
    lqr = LQRController.from_system(system, np.zeros(4), Q=np.diag([10, 1, 100, 1]), R=[[0.1]])
    assert np.all(lqr.closed_loop_poles.real < 0)
    h = Simulator(system, lqr).run(x0=[0, 0, 0.2, 0], dt=0.001, tf=5.0, reference=np.zeros(4))
    assert np.max(np.abs(h["state"][:, 2])) < 0.25
    assert np.allclose(h["state"][-1], 0.0, atol=1e-2)


def test_lqr_tracks_cart_position_reference():
    system = CartPole()
    lqr = LQRController.from_system(system, np.zeros(4), Q=np.diag([10, 1, 100, 1]), R=[[0.1]])
    h = Simulator(system, lqr).run(x0=[0, 0, 0, 0], dt=0.001, tf=8.0, reference=[1.0, 0, 0, 0])
    assert abs(h["state"][-1, 0] - 1.0) < 1e-2

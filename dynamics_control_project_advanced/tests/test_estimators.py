import numpy as np

from controllers.lqr import LQRController
from estimators.ekf import EKF
from estimators.kalman import KalmanFilter
from simulation.simulator import Simulator
from systems.cart_pole import CartPole
from systems.mass_spring_damper import MassSpringDamper
from systems.pendulum import Pendulum


def test_kalman_filter_estimates_unmeasured_velocity():
    system = MassSpringDamper(m=1.0, k=10.0, c=0.5)
    A, B = system.linear_model()
    dt, std = 0.001, 0.02
    kf = KalmanFilter.from_continuous(A, B, [[1.0, 0.0]], Q=np.diag([1e-8, 1e-6]), R=[[std**2]],
                                      P0=np.eye(2), x0=[0.0, 0.0], dt=dt)
    rng = np.random.default_rng(1)
    h = Simulator(system, observer=kf).run(x0=[1.0, 0.0], dt=dt, tf=3.0, measurement=lambda x: x[:1],
                                           noise=lambda t: rng.normal(0, std, 1))
    tail = slice(-1000, None)
    err = h["x_hat"][tail] - h["state"][tail]
    meas_err = h["y"][tail, 0] - h["state"][tail, 0]
    assert np.sqrt(np.mean(err[:, 0]**2)) < 0.5 * np.sqrt(np.mean(meas_err**2))
    assert np.sqrt(np.mean(err[:, 1]**2)) < 0.05


def test_ekf_tracks_pendulum_from_angle_only():
    system = Pendulum(b=0.2)
    dt, std = 0.001, 0.01
    ekf = EKF(system.dynamics, lambda x: x[:1], x0=[0.0, 0.0], P0=np.eye(2),
              Q=np.diag([1e-8, 1e-5]), R=[[std**2]])
    rng = np.random.default_rng(2)
    h = Simulator(system, observer=ekf).run(x0=[1.0, 0.0], dt=dt, tf=3.0, measurement=lambda x: x[:1],
                                            noise=lambda t: rng.normal(0, std, 1))
    assert np.max(np.abs(h["x_hat"][-1000:] - h["state"][-1000:])) < 0.05


def test_lqr_with_ekf_in_the_loop_balances_cart_pole():
    system = CartPole()
    lqr = LQRController.from_system(system, np.zeros(4), Q=np.diag([10, 1, 100, 1]), R=[[0.1]])
    def meas(x):
        return x[[0, 2]]
    ekf = EKF(system.dynamics, meas, x0=np.zeros(4), P0=np.eye(4) * 1e-2,
              Q=np.eye(4) * 1e-6, R=np.eye(2) * 1e-4)
    rng = np.random.default_rng(3)
    h = Simulator(system, lqr, observer=ekf).run(
        x0=[0, 0, 0.2, 0], dt=0.001, tf=5.0, reference=np.zeros(4), measurement=meas,
        noise=lambda t: rng.normal(0, 0.01, 2), use_estimate=True)
    assert np.max(np.abs(h["state"][-500:, [0, 2]])) < 0.05

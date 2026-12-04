import numpy as np

from controllers.pid import PID
from simulation.simulator import Simulator
from systems.mass_spring_damper import MassSpringDamper


def test_pid_compute():
    pid = PID(kp=1.0, ki=0.5, kd=0.1)
    u = pid.compute(error=1.0, dt=0.01)
    assert isinstance(u, float)


def test_no_derivative_kick_on_first_sample():
    pid = PID(kp=0.0, ki=0.0, kd=1.0)
    assert pid.compute(error=1.0, dt=0.001) == 0.0
    assert np.isclose(pid.compute(error=2.0, dt=0.001), 1000.0)


def test_anti_windup_stops_integrating_when_saturated():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, u_min=-1.0, u_max=1.0)
    for _ in range(1000):
        pid.compute(error=10.0, dt=0.01)
    assert pid.integral <= 1.0


def test_closed_loop_reaches_reference():
    system = MassSpringDamper(m=1.0, k=10.0, c=1.0)
    h = Simulator(system, PID(kp=40.0, ki=40.0, kd=10.0)).run(x0=[0, 0], dt=0.001, tf=5.0, reference=1.0)
    assert abs(h["state"][-1, 0] - 1.0) < 1e-3

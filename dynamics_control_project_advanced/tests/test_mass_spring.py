import numpy as np

from systems.mass_spring_damper import MassSpringDamper


def test_dynamics():
    system = MassSpringDamper(m=2.0, k=10.0, c=1.0)
    x_dot, x_ddot = system.dynamics(0.0, np.array([0.1, 0.2]), 1.0)
    assert x_dot == 0.2
    assert np.isclose(x_ddot, (1.0 - 1.0*0.2 - 10.0*0.1) / 2.0)


def test_linear_model_matches_dynamics():
    system = MassSpringDamper(m=2.0, k=10.0, c=1.0)
    A, B = system.linear_model()
    x, u = np.array([0.3, -0.4]), 0.7
    assert np.allclose(A @ x + B[:, 0] * u, system.dynamics(0.0, x, u))

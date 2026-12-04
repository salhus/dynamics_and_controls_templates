import numpy as np
import sympy as sp

from core.physics_engine import PhysicsEngine
from systems.pendulum import Pendulum


def test_lagrangian_pendulum_matches_hand_derived_model():
    m, l, g, b = 1.3, 0.7, 9.81, 0.2
    th, dth, tau = sp.symbols("theta dtheta tau")
    L = sp.Rational(1, 2) * m * l**2 * dth**2 + m * g * l * sp.cos(th)
    engine = PhysicsEngine([th], [dth], L, generalized_forces=[tau - b * dth], inputs=[tau])
    reference = Pendulum(m=m, l=l, g=g, b=b)
    for state, u in [([0.3, -0.5], 0.0), ([2.0, 1.0], 1.5)]:
        assert np.allclose(engine.dynamics(0.0, state, u), reference.dynamics(0.0, state, u))


def test_coupled_two_dof_system():
    # Two masses joined by a spring: M = diag(m1, m2)
    x1, x2, v1, v2 = sp.symbols("x1 x2 v1 v2")
    m1, m2, k = 1.0, 2.0, 3.0
    L = 0.5*m1*v1**2 + 0.5*m2*v2**2 - 0.5*k*(x2 - x1)**2
    engine = PhysicsEngine([x1, x2], [v1, v2], L)
    acc = engine.accelerations([0.0, 1.0], [0.0, 0.0])
    assert np.allclose(acc, [k / m1, -k / m2])

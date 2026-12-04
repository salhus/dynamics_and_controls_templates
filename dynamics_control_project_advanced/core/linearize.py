"""Numerical Jacobians / linearization via central finite differences."""

import numpy as np


def jacobian(func, x, eps=1e-6):
    """Jacobian of a vector function ``func(x)`` evaluated at ``x``."""
    x = np.asarray(x, dtype=float)
    f0 = np.atleast_1d(func(x))
    J = np.zeros((f0.size, x.size))
    for i in range(x.size):
        dx = np.zeros_like(x)
        dx[i] = eps
        J[:, i] = (np.atleast_1d(func(x + dx)) - np.atleast_1d(func(x - dx))) / (2 * eps)
    return J


def linearize(dynamics, x_eq, u_eq=0.0, t=0.0, eps=1e-6):
    """Linearize ``dynamics(t, x, u)`` about (x_eq, u_eq).

    Returns continuous-time matrices (A, B) such that
    d(dx)/dt ~= A dx + B du.
    """
    x_eq = np.asarray(x_eq, dtype=float)
    u_eq = np.atleast_1d(np.asarray(u_eq, dtype=float))

    def _u(u):
        return u[0] if u.size == 1 else u

    A = jacobian(lambda x: dynamics(t, x, _u(u_eq)), x_eq, eps)
    B = jacobian(lambda u: dynamics(t, x_eq, _u(u)), u_eq, eps)
    return A, B

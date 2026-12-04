"""Continuous-time infinite-horizon LQR: u = u_eq - K (x - x_ref)."""

import numpy as np
from scipy.linalg import solve_continuous_are

from controllers.base import Controller
from core.linearize import linearize


class LQRController(Controller):
    def __init__(self, A, B, Q, R, u_eq=0.0, u_min=-np.inf, u_max=np.inf):
        self.A = np.atleast_2d(np.asarray(A, dtype=float))
        self.B = np.asarray(B, dtype=float).reshape(self.A.shape[0], -1)
        self.Q = np.atleast_2d(np.asarray(Q, dtype=float))
        self.R = np.atleast_2d(np.asarray(R, dtype=float))
        self.u_eq = np.atleast_1d(np.asarray(u_eq, dtype=float))
        self.u_min, self.u_max = u_min, u_max
        self.K, self.P = self._lqr(self.A, self.B, self.Q, self.R)

    @classmethod
    def from_system(cls, system, x_eq, Q, R, u_eq=0.0, **kwargs):
        """Design an LQR by linearizing ``system.dynamics`` about (x_eq, u_eq)."""
        A, B = linearize(system.dynamics, x_eq, u_eq)
        return cls(A, B, Q, R, u_eq=u_eq, **kwargs)

    @staticmethod
    def _lqr(A, B, Q, R):
        P = solve_continuous_are(A, B, Q, R)
        K = np.linalg.solve(R, B.T @ P)
        return K, P

    @property
    def closed_loop_poles(self):
        return np.linalg.eigvals(self.A - self.B @ self.K)

    def compute(self, x, x_ref=None):
        x = np.asarray(x, dtype=float)
        x_ref = np.zeros_like(x) if x_ref is None else np.broadcast_to(np.asarray(x_ref, dtype=float), x.shape)
        u = np.clip(self.u_eq - self.K @ (x - x_ref), self.u_min, self.u_max)
        return float(u[0]) if u.size == 1 else u

    def control(self, t, state, reference, dt):
        return self.compute(state, reference)

"""Extended Kalman filter for continuous dynamics x_dot = f(t, x, u), y = h(x)."""

import numpy as np

from core.integrators import get_integrator
from core.linearize import jacobian


class EKF:
    def __init__(self, f, h, x0, P0, Q, R, integrator='rk4'):
        self.f = f
        self.h = h
        self.x = np.asarray(x0, dtype=float).copy()
        self.P = np.atleast_2d(np.asarray(P0, dtype=float)).copy()
        self.Q = np.atleast_2d(np.asarray(Q, dtype=float))
        self.R = np.atleast_2d(np.asarray(R, dtype=float))
        self._step = get_integrator(integrator)
        self.t = 0.0

    def predict(self, u, dt):
        def step(x):
            return self._step(self.f, self.t, x, u, dt)
        F = jacobian(step, self.x)
        self.x = step(self.x)
        self.P = F @ self.P @ F.T + self.Q
        self.t += dt
        return self.x

    def update(self, y):
        y = np.atleast_1d(np.asarray(y, dtype=float))
        H = jacobian(lambda x: np.atleast_1d(self.h(x)), self.x)
        S = H @ self.P @ H.T + self.R
        K = np.linalg.solve(S, H @ self.P).T
        self.x = self.x + K @ (y - np.atleast_1d(self.h(self.x)))
        I_KH = np.eye(len(self.x)) - K @ H
        self.P = I_KH @ self.P @ I_KH.T + K @ self.R @ K.T
        return self.x

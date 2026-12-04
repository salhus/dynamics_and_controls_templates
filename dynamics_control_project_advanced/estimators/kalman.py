"""Linear discrete-time Kalman filter."""

import numpy as np
from scipy.linalg import expm


class KalmanFilter:
    """x[k+1] = A x[k] + B u[k] + w,  y[k] = C x[k] + v."""

    def __init__(self, A, B, C, Q, R, P0, x0):
        self.A = np.atleast_2d(np.asarray(A, dtype=float))
        n = self.A.shape[0]
        self.B = np.asarray(B, dtype=float).reshape(n, -1)
        self.C = np.asarray(C, dtype=float).reshape(-1, n)
        self.Q = np.atleast_2d(np.asarray(Q, dtype=float))
        self.R = np.atleast_2d(np.asarray(R, dtype=float))
        self.P = np.atleast_2d(np.asarray(P0, dtype=float)).copy()
        self.x = np.asarray(x0, dtype=float).copy()

    @classmethod
    def from_continuous(cls, A, B, C, Q, R, P0, x0, dt):
        """Discretize (A, B) with a zero-order hold, then build the filter."""
        A = np.atleast_2d(np.asarray(A, dtype=float))
        n = A.shape[0]
        B = np.asarray(B, dtype=float).reshape(n, -1)
        m = B.shape[1]
        block = np.zeros((n + m, n + m))
        block[:n, :n], block[:n, n:] = A, B
        Md = expm(block * dt)
        return cls(Md[:n, :n], Md[:n, n:], C, Q, R, P0, x0)

    def predict(self, u, dt=None):
        """Time update. ``dt`` is accepted for interface parity with EKF."""
        u = np.atleast_1d(np.asarray(u, dtype=float))
        self.x = self.A @ self.x + self.B @ u
        self.P = self.A @ self.P @ self.A.T + self.Q
        return self.x

    def update(self, y):
        y = np.atleast_1d(np.asarray(y, dtype=float))
        S = self.C @ self.P @ self.C.T + self.R
        K = np.linalg.solve(S, self.C @ self.P).T
        self.x = self.x + K @ (y - self.C @ self.x)
        # Joseph form keeps P symmetric positive semi-definite
        I_KC = np.eye(len(self.x)) - K @ self.C
        self.P = I_KC @ self.P @ I_KC.T + K @ self.R @ K.T
        return self.x

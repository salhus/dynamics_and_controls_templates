"""Mass-spring-damper: m x_ddot + c x_dot + k x = u."""

from dataclasses import dataclass

import numpy as np


@dataclass
class MassSpringDamper:
    m: float
    k: float
    c: float

    state_names = ("x [m]", "x_dot [m/s]")

    def dynamics(self, t, state, u):
        x, x_dot = state
        x_ddot = (u - self.c*x_dot - self.k*x)/self.m
        return np.array([x_dot, x_ddot])

    def linear_model(self):
        """Exact continuous-time (A, B)."""
        A = np.array([[0.0, 1.0], [-self.k/self.m, -self.c/self.m]])
        B = np.array([[0.0], [1.0/self.m]])
        return A, B

"""Damped pendulum with torque input. theta = 0 is hanging straight down."""

import numpy as np


class Pendulum:
    state_names = ("theta [rad]", "theta_dot [rad/s]")

    def __init__(self, m=1.0, l=1.0, g=9.81, b=0.1):
        self.m = m
        self.l = l
        self.g = g
        self.b = b

    def dynamics(self, t, state, u):
        theta, theta_dot = state
        theta_ddot = (u - self.b * theta_dot - self.m*self.g*self.l*np.sin(theta)) / (self.m*self.l**2)
        return np.array([theta_dot, theta_ddot])

    def gravity_torque(self, theta):
        """Torque needed to hold the pendulum still at ``theta``."""
        return self.m*self.g*self.l*np.sin(theta)

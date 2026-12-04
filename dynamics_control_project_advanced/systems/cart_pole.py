"""Cart-pole (Barto, Sutton & Anderson 1983).

state = [x, x_dot, theta, theta_dot], theta = 0 is the pole pointing straight
UP (unstable equilibrium). ``l`` is the distance from the pivot to the pole's
centre of mass (half the pole length). ``u`` is the horizontal force on the cart.
"""

import numpy as np


class CartPole:
    state_names = ("x [m]", "x_dot [m/s]", "theta [rad]", "theta_dot [rad/s]")

    def __init__(self, m_cart=1.0, m_pole=0.1, l=0.5, g=9.81):
        self.m_cart = m_cart
        self.m_pole = m_pole
        self.l = l
        self.g = g

    def dynamics(self, t, state, u):
        x, x_dot, theta, theta_dot = state
        M = self.m_cart + self.m_pole
        sin_theta = np.sin(theta)
        cos_theta = np.cos(theta)
        total = self.m_pole * self.l * theta_dot**2 * sin_theta
        theta_ddot = (self.g * sin_theta - cos_theta * (u + total)/M) / (self.l * (4.0/3 - self.m_pole * cos_theta**2 / M))
        x_ddot = (u + self.m_pole*self.l*(theta_dot**2*sin_theta - theta_ddot*cos_theta)) / M
        return np.array([x_dot, x_ddot, theta_dot, theta_ddot])

    @staticmethod
    def upright_equilibrium():
        return np.zeros(4)

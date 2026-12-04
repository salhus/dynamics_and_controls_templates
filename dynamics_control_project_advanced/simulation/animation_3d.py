"""2D animations of the pendulum and cart-pole (real-time playback)."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

FPS = 30


def _frame_indices(t):
    t = np.asarray(t)
    dt = t[1] - t[0] if len(t) > 1 else 1.0 / FPS
    stride = max(1, int(round(1.0 / (FPS * dt))))
    return np.arange(0, len(t), stride)


def animate_pendulum(history, l=1.0, show=True):
    """Pendulum with theta = 0 hanging down."""
    state = np.asarray(history["state"])
    theta = state[:, 0]
    x_bob, y_bob = l*np.sin(theta), -l*np.cos(theta)

    fig, ax = plt.subplots()
    ax.set_aspect("equal")
    ax.set_xlim(-1.2*l, 1.2*l)
    ax.set_ylim(-1.2*l, 1.2*l)
    ax.grid(True)
    ax.set_title("Pendulum")
    line, = ax.plot([], [], "o-", lw=2)
    frames = _frame_indices(history["t"])

    def update(k):
        line.set_data([0, x_bob[k]], [0, y_bob[k]])
        return line,

    anim = FuncAnimation(fig, update, frames=frames, blit=True, interval=1000/FPS)
    if show:
        plt.show()
    return anim


def animate_cart_pole(history, l=0.5, show=True):
    """Cart-pole with theta = 0 pointing up; the pole is drawn with length 2l."""
    state = np.asarray(history["state"])
    x_cart, theta = state[:, 0], state[:, 2]
    length = 2 * l
    x_tip, y_tip = x_cart + length*np.sin(theta), length*np.cos(theta)

    fig, ax = plt.subplots()
    ax.set_aspect("equal")
    margin = length + 0.3
    ax.set_xlim(x_cart.min() - margin, x_cart.max() + margin)
    ax.set_ylim(-length - 0.3, length + 0.3)
    ax.axhline(0, color="gray", lw=1)
    ax.set_title("Cart-Pole")
    cart, = ax.plot([], [], "s", markersize=20)
    pole, = ax.plot([], [], "o-", lw=3)
    frames = _frame_indices(history["t"])

    def update(k):
        cart.set_data([x_cart[k]], [0])
        pole.set_data([x_cart[k], x_tip[k]], [0, y_tip[k]])
        return cart, pole

    anim = FuncAnimation(fig, update, frames=frames, blit=True, interval=1000/FPS)
    if show:
        plt.show()
    return anim

"""Interactive gain tuning with Matplotlib sliders.

  python -m gui.pid_lqr_tuner            # PID on the mass-spring-damper
  python -m gui.pid_lqr_tuner --mode lqr # LQR weights on the cart-pole
"""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.widgets import Slider  # noqa: E402

from examples.run_cart_pole import run_cart_pole  # noqa: E402
from examples.run_mass_spring import run_mass_spring  # noqa: E402

# Coarser step keeps slider updates responsive
DT = 0.002


def _make_figure(n_plots):
    fig, axs = plt.subplots(n_plots, 1, figsize=(7, 7), sharex=True)
    fig.subplots_adjust(left=0.15, bottom=0.30, hspace=0.35)
    slider_axes = [fig.add_axes([0.20, 0.17 - 0.05*i, 0.65, 0.03]) for i in range(3)]
    return fig, axs, slider_axes


def pid_tuner(show=True):
    fig, axs, sax = _make_figure(2)
    sliders = [
        Slider(sax[0], "Kp", 0.0, 200.0, valinit=40.0),
        Slider(sax[1], "Ki", 0.0, 200.0, valinit=40.0),
        Slider(sax[2], "Kd", 0.0, 50.0, valinit=10.0),
    ]
    pos_line, = axs[0].plot([], [], label="x")
    axs[0].axhline(1.0, ls=":", color="k", label="reference")
    u_line, = axs[1].plot([], [])
    axs[0].set_ylabel("Position x [m]")
    axs[0].legend(loc="lower right")
    axs[1].set_ylabel("Control u [N]")
    axs[1].set_xlabel("Time [s]")
    fig.suptitle("PID tuning - mass-spring-damper step response")

    def update(_=None):
        kp, ki, kd = (s.val for s in sliders)
        h = run_mass_spring(kp=kp, ki=ki, kd=kd, dt=DT)
        pos_line.set_data(h["t"], h["state"][:, 0])
        u_line.set_data(h["t"], h["u"])
        for ax in axs:
            ax.relim()
            ax.autoscale_view()
            ax.grid(True)
        fig.canvas.draw_idle()

    for s in sliders:
        s.on_changed(update)
    update()
    if show:
        plt.show()
    return fig, sliders


def lqr_tuner(show=True):
    fig, axs, sax = _make_figure(3)
    sliders = [
        Slider(sax[0], "log10 Q_x", -2.0, 3.0, valinit=1.0),
        Slider(sax[1], "log10 Q_theta", -1.0, 4.0, valinit=2.0),
        Slider(sax[2], "log10 R", -3.0, 2.0, valinit=-1.0),
    ]
    lines = [ax.plot([], [])[0] for ax in axs]
    for ax, label in zip(axs, ["Cart x [m]", "Pole theta [rad]", "Force u [N]"]):
        ax.set_ylabel(label)
    axs[-1].set_xlabel("Time [s]")
    title = fig.suptitle("")

    def update(_=None):
        qx, qth, r = (10**s.val for s in sliders)
        Q = np.diag([qx, 1.0, qth, 1.0])
        _, ctrl, h = run_cart_pole(Q=Q, R=[[r]], dt=DT)
        lines[0].set_data(h["t"], h["state"][:, 0])
        lines[1].set_data(h["t"], h["state"][:, 2])
        lines[2].set_data(h["t"], h["u"])
        for ax in axs:
            ax.relim()
            ax.autoscale_view()
            ax.grid(True)
        title.set_text("LQR tuning - cart-pole from theta0 = 0.2 rad\nK = "
                       + np.array2string(ctrl.K.ravel(), precision=2))
        fig.canvas.draw_idle()

    for s in sliders:
        s.on_changed(update)
    update()
    if show:
        plt.show()
    return fig, sliders


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mode", choices=["pid", "lqr"], default="pid")
    args = parser.parse_args(argv)
    (pid_tuner if args.mode == "pid" else lqr_tuner)()


if __name__ == "__main__":
    main()

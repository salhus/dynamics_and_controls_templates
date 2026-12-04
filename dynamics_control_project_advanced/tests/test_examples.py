"""Smoke tests: every example / GUI entry point runs headless."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from examples import run_cart_pole, run_cart_pole_full, run_mass_spring, run_pendulum  # noqa: E402
from gui import pid_lqr_tuner  # noqa: E402
from simulation.animation_3d import animate_cart_pole, animate_pendulum  # noqa: E402


def test_examples_run_headless():
    h = run_mass_spring.main(["--no-show"])
    assert abs(h["state"][-1, 0] - 1.0) < 0.05
    h = run_pendulum.main(["--no-show"])
    assert abs(h["state"][-1, 0] - np.pi / 4) < 0.05
    h = run_cart_pole.main(["--no-show"])
    assert np.allclose(h["state"][-1], 0.0, atol=1e-2)
    h = run_cart_pole_full.main(["--no-show", "--no-pdf"])
    assert abs(h["state"][-1, 0] - 1.0) < 1e-2


def test_gui_and_animations_build():
    pid_lqr_tuner.pid_tuner(show=False)
    pid_lqr_tuner.lqr_tuner(show=False)
    _, _, h = run_cart_pole.run_cart_pole(tf=0.5)
    animate_cart_pole(h, show=False)
    animate_pendulum(run_pendulum.run_pendulum(tf=0.5), show=False)
    plt.close("all")

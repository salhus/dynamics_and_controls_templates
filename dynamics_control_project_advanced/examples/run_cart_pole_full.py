"""Cart-pole end-to-end: LQR balance + move cart, plots, animation and PDF report.

Run from the project folder:  python -m examples.run_cart_pole_full [--no-show] [--no-pdf]
"""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import numpy as np  # noqa: E402

from examples.run_cart_pole import Q_DEFAULT, R_DEFAULT, run_cart_pole  # noqa: E402
from report.latex import REPORT_DIR, compile_latex  # noqa: E402
from simulation.animation_3d import animate_cart_pole  # noqa: E402
from simulation.plotting import plot_history  # noqa: E402
from systems.cart_pole import CartPole  # noqa: E402


def _bmatrix(M, fmt="{:.3g}"):
    M = np.atleast_2d(np.real_if_close(M))
    rows = [" & ".join(fmt.format(v) for v in row) for row in M]
    return r"\begin{bmatrix}" + r" \\ ".join(rows) + r"\end{bmatrix}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-show", action="store_true", help="don't open plot/animation windows")
    parser.add_argument("--no-pdf", action="store_true", help="skip the LaTeX/PDF report")
    args = parser.parse_args(argv)
    show = not args.no_show

    # --- 1. Simulate: start tilted 0.2 rad, move the cart to x = 1 m ---
    x0 = [0.0, 0.0, 0.2, 0.0]
    reference = [1.0, 0.0, 0.0, 0.0]
    system, controller, history = run_cart_pole(x0=x0, reference=reference, tf=6.0)
    final = history["state"][-1]
    print("Final state [x, x_dot, theta, theta_dot]:", np.round(final, 5))

    # --- 2. Interactive plot + animation ---
    plot_history(history, title="Cart-Pole: LQR", state_names=CartPole.state_names,
                 reference_index=0, show=show)
    if show:
        animate_cart_pole(history, l=system.l)

    if args.no_pdf:
        return history

    # --- 3. PDF report ---
    plot_path = REPORT_DIR / "cart_pole_plot.png"
    plot_history(history, title="Cart-Pole: LQR", state_names=CartPole.state_names,
                 reference_index=0, show=False, save_path=plot_path)

    final_tex = _bmatrix(final[:, None], "{:.4f}")
    x0_tex = _bmatrix(np.array(x0)[:, None])
    ref_tex = _bmatrix(np.array(reference)[:, None])
    poles = ", ".join(f"{p.real:.2f}{p.imag:+.2f}j" for p in controller.closed_loop_poles)
    tex = rf"""
\documentclass{{article}}
\usepackage{{graphicx}}
\usepackage{{amsmath}}
\usepackage[margin=1in]{{geometry}}
\begin{{document}}
\section*{{Cart-Pole LQR Simulation}}
Parameters: $m_c={system.m_cart:g}$\,kg, $m_p={system.m_pole:g}$\,kg,
$l={system.l:g}$\,m, $g={system.g:g}$\,m/s$^2$.
State $x = [x,\ \dot x,\ \theta,\ \dot\theta]^T$ with $\theta = 0$ upright.

The LQR is designed on the model linearized about the upright equilibrium:
\[
Q = {_bmatrix(Q_DEFAULT)}, \quad R = {_bmatrix(R_DEFAULT)}, \quad
K = {_bmatrix(controller.K)}
\]
Closed-loop poles: {poles}.

Initial state ${x0_tex}$, reference ${ref_tex}$, final state ${final_tex}$.

\begin{{center}}
\includegraphics[width=0.9\textwidth]{{{plot_path.name}}}
\end{{center}}
\end{{document}}
"""
    tex_path = REPORT_DIR / "cart_pole_report.tex"
    tex_path.write_text(tex)
    pdf = compile_latex(tex_path)
    if pdf:
        print("PDF report generated at:", pdf)
    return history


if __name__ == "__main__":
    main()

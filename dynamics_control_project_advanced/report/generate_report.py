"""Mass-spring-damper PID report.

Run from the project folder with:  python -m report.generate_report
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from examples.run_mass_spring import run_mass_spring  # noqa: E402
from report.latex import REPORT_DIR, compile_latex  # noqa: E402
from simulation.plotting import plot_history  # noqa: E402
from systems.mass_spring_damper import MassSpringDamper  # noqa: E402


def main():
    kp, ki, kd = 40.0, 40.0, 10.0
    history = run_mass_spring(kp=kp, ki=ki, kd=kd)

    plot_path = REPORT_DIR / "mass_spring_plot.png"
    plot_history(history, title="Mass-Spring-Damper PID", show=False, save_path=plot_path,
                 state_names=MassSpringDamper.state_names, reference_index=0)

    x_final = history["state"][-1, 0]
    tex = rf"""
\documentclass{{article}}
\usepackage{{graphicx}}
\usepackage[margin=1in]{{geometry}}
\begin{{document}}
\section*{{Mass-Spring-Damper Simulation}}
PID gains: $K_p={kp:g}$, $K_i={ki:g}$, $K_d={kd:g}$. Step reference $r=1$.
Final position: $x(t_f) = {x_final:.4f}$.

\includegraphics[width=0.9\textwidth]{{{plot_path.name}}}
\end{{document}}
"""
    tex_path = REPORT_DIR / "report.tex"
    tex_path.write_text(tex)
    pdf = compile_latex(tex_path)
    if pdf:
        print("PDF report generated at:", pdf)


if __name__ == "__main__":
    main()

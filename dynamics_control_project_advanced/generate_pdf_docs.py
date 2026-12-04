"""Generate the usage guide as report/USAGE_DOC.{tex,pdf}.

Run from the project folder:  python generate_pdf_docs.py
"""

from report.latex import REPORT_DIR, compile_latex

tex_content = r"""
\documentclass[a4paper,11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{listings}
\usepackage{xcolor}
\usepackage{graphicx}
\usepackage{hyperref}

\definecolor{codegray}{rgb}{0.5,0.5,0.5}
\definecolor{codepurple}{rgb}{0.58,0,0.82}
\definecolor{backcolour}{rgb}{0.95,0.95,0.92}

\lstdefinestyle{mystyle}{
    backgroundcolor=\color{backcolour},
    commentstyle=\color{codegray},
    keywordstyle=\color{blue},
    numberstyle=\tiny\color{codegray},
    stringstyle=\color{codepurple},
    basicstyle=\ttfamily\footnotesize,
    breakatwhitespace=false,
    breaklines=true,
    captionpos=b,
    keepspaces=true,
    numbers=left,
    numbersep=5pt,
    showspaces=false,
    showstringspaces=false,
    showtabs=false,
    tabsize=2
}

\lstset{style=mystyle}

\begin{document}

\title{Dynamics \& Control Project -- Usage Guide}
\author{}
\date{\today}
\maketitle


\section*{1. Project Structure}

\begin{verbatim}
core/          # Integrators, linearization, Lagrangian physics engine
systems/       # Mass-spring-damper, pendulum, cart-pole
controllers/   # Controller base class, PID, LQR
estimators/    # Kalman filter, EKF
simulation/    # Simulator, plotting, animations
examples/      # Example scripts
gui/           # Interactive PID / LQR tuner
report/        # LaTeX helpers, generated PDFs & plots
tests/         # pytest suite
\end{verbatim}


\section*{2. Setup}

All commands are run from the \texttt{dynamics\_control\_project\_advanced} folder.

\begin{lstlisting}[language=bash]
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
\end{lstlisting}

\section*{3. Running Examples}

\begin{lstlisting}[language=bash]
python3 -m examples.run_mass_spring      # PID + Kalman filter
python3 -m examples.run_pendulum         # PID + EKF, animation
python3 -m examples.run_cart_pole        # LQR balance
python3 -m examples.run_cart_pole_full   # LQR, animation, PDF report
python3 -m gui.pid_lqr_tuner --mode pid  # or --mode lqr
\end{lstlisting}

Add \texttt{--no-show} to the example scripts to run without opening windows.

\section*{4. Systems}

Every system exposes \texttt{dynamics(t, state, u)} returning $\dot x$.

\begin{lstlisting}[language=python]
from systems.cart_pole import CartPole
system = CartPole(m_cart=1.0, m_pole=0.1, l=0.5, g=9.81)
state_dot = system.dynamics(t=0.0, state=[0, 0, 0.1, 0], u=0.0)
\end{lstlisting}

\section*{5. Controllers}

Controllers subclass \texttt{controllers.base.Controller} and implement
\texttt{control(t, state, reference, dt)}.

\begin{lstlisting}[language=python]
import numpy as np
from controllers.pid import PID
from controllers.lqr import LQRController

pid = PID(kp=40, ki=40, kd=10, state_index=0)   # regulates state[0]
u = pid.compute(error=0.5, dt=0.001)

lqr = LQRController.from_system(system, x_eq=np.zeros(4),
                                Q=np.diag([10, 1, 100, 1]), R=[[0.1]])
\end{lstlisting}

\section*{6. Simulator}

\begin{lstlisting}[language=python]
from simulation.simulator import Simulator
sim = Simulator(system, lqr)
history = sim.run(x0=[0, 0, 0.2, 0], dt=0.001, tf=5.0,
                  reference=np.zeros(4), integrator="rk4")
# history: dict of numpy arrays t, state, u, y, reference (+ x_hat)
\end{lstlisting}

\section*{7. Estimators}

\begin{lstlisting}[language=python]
from estimators.ekf import EKF
ekf = EKF(system.dynamics, h=lambda x: x[[0, 2]], x0=np.zeros(4),
          P0=np.eye(4) * 1e-2, Q=np.eye(4) * 1e-6, R=np.eye(2) * 1e-4)
sim = Simulator(system, lqr, observer=ekf)
history = sim.run(x0=[0, 0, 0.2, 0], dt=0.001, tf=5.0, reference=np.zeros(4),
                  measurement=lambda x: x[[0, 2]], use_estimate=True)
\end{lstlisting}

\section*{8. Plotting \& Animation}

\begin{lstlisting}[language=python]
from simulation.plotting import plot_history
from simulation.animation_3d import animate_cart_pole
plot_history(history, title="Cart-Pole", state_names=CartPole.state_names,
             show=True, save_path="report/plot.png")
animate_cart_pole(history, l=0.5)
\end{lstlisting}

\section*{9. PDF Reports}

\begin{lstlisting}[language=python]
from report.latex import compile_latex
compile_latex("report/my_report.tex")   # needs pdflatex on PATH
\end{lstlisting}

\section*{10. Testing}

\begin{lstlisting}[language=bash]
python3 -m pytest tests/
\end{lstlisting}

\section*{11. Extending the Project}

\begin{itemize}
  \item New systems: implement \texttt{dynamics(t, state, u)}, or derive it from a Lagrangian with \texttt{core.physics\_engine.PhysicsEngine}.
  \item New controllers: inherit \texttt{Controller} and implement \texttt{control(t, state, reference, dt)}.
  \item New estimators: implement \texttt{predict(u, dt)} and \texttt{update(y)}.
\end{itemize}

\section*{12. Dependencies}

numpy, scipy, matplotlib, sympy, pytest; optional \texttt{pdflatex} for PDF reports.

\end{document}
"""


def main():
    tex_path = REPORT_DIR / "USAGE_DOC.tex"
    tex_path.write_text(tex_content)
    pdf = compile_latex(tex_path, runs=2)
    if pdf:
        print("PDF documentation generated at:", pdf)


if __name__ == "__main__":
    main()

"""Generate the project description as report/PROJECT_DOC.{tex,pdf,md}.

Run from the project folder:  python generate_description_and_docs.py
"""

from report.latex import REPORT_DIR, compile_latex

STRUCTURE = """\
core/          # Integrators, numerical linearization, Lagrangian physics engine
systems/       # Mass-spring-damper, pendulum, cart-pole
controllers/   # Controller base class, PID, LQR
estimators/    # Kalman filter, extended Kalman filter
simulation/    # Simulator, plotting, animations
examples/      # Runnable example scripts
gui/           # Interactive PID / LQR tuner (Matplotlib sliders)
report/        # LaTeX helpers + generated PDFs and plots
tests/         # pytest test-suite
requirements.txt
README.md"""

latex_content = r"""
\documentclass{article}
\usepackage[margin=1in]{geometry}
\usepackage{graphicx}
\usepackage{hyperref}
\usepackage[utf8]{inputenc}

\title{Dynamics \& Control Learning Project}
\author{Generated Documentation}
\date{\today}

\begin{document}
\maketitle

\section*{Project Description}

The \textbf{Dynamics \& Control Learning Project} is a hands-on Python framework designed to help users explore \textbf{classical mechanics, control theory, state estimation and numerical simulation} using modular, reusable code.

\subsection*{Overview}
This project provides implementations for:
\begin{itemize}
  \item \textbf{Physical systems}: mass-spring-damper, pendulum, cart-pole.
  \item \textbf{Modelling}: automatic equations of motion from a Lagrangian (SymPy) and numerical linearization.
  \item \textbf{Controllers}: PID (with anti-windup) and LQR, behind a common \texttt{Controller} interface.
  \item \textbf{Estimators}: linear Kalman filter and extended Kalman filter.
  \item \textbf{Simulation}: fixed-step RK4 or Euler integration with noise, disturbances and observers in the loop.
  \item \textbf{Visualization}: plots of states/estimates, pendulum and cart-pole animations, interactive gain tuners.
  \item \textbf{Report generation}: automatic creation of plots and PDF reports.
\end{itemize}

\subsection*{Purpose}
The main goals of the project are:
\begin{enumerate}
  \item Teach Python programming concepts: classes, modules, abstract base classes, dataclasses.
  \item Introduce control theory: PID and LQR control, feedback loops, linearization, system response.
  \item Introduce state estimation: Kalman and extended Kalman filtering from noisy, partial measurements.
  \item Practice numerical simulation: Euler and RK4 integration, collecting simulation history.
  \item Visualize and report results: generate plots, animations, and PDF reports.
\end{enumerate}

\subsection*{Target Audience}
\begin{itemize}
  \item Beginner to Intermediate Python programmers learning scientific computing.
  \item Engineering students in mechanical, electrical, or aerospace fields.
  \item Researchers or hobbyists testing control strategies on classical systems.
\end{itemize}

\subsection*{Required Knowledge}
\begin{itemize}
  \item Basic Python programming (functions, classes, modules).
  \item NumPy for numerical computation.
  \item Mechanics and dynamics (Newton's laws, Lagrangian mechanics, mass-spring-damper, pendulum).
  \item Control systems basics (PID, state feedback, feedback loops).
  \item Optional: LaTeX for customizing PDF reports.
\end{itemize}

\subsection*{Learning Outcomes}
After completing examples and exercises, users will be able to:
\begin{itemize}
  \item Implement new dynamic systems, controllers and estimators.
  \item Design LQR controllers from linearized nonlinear models.
  \item Simulate and visualize system behavior under different controllers.
  \item Analyze system response to various inputs, noise and disturbances.
  \item Generate professional reports summarizing simulations with plots and figures.
\end{itemize}

\section*{Project Structure}
\begin{verbatim}
""" + STRUCTURE + r"""
\end{verbatim}

\end{document}
"""

markdown_content = f"""# Dynamics & Control Learning Project

## Project Description

The **Dynamics & Control Learning Project** is a hands-on Python framework designed to explore classical mechanics, control theory, state estimation and numerical simulation.

### Overview

- **Physical systems**: mass-spring-damper, pendulum, cart-pole
- **Modelling**: Lagrangian equations of motion (SymPy), numerical linearization
- **Controllers**: PID (anti-windup) and LQR behind a common `Controller` interface
- **Estimators**: Kalman filter and extended Kalman filter
- **Simulation**: RK4 / Euler integration with noise, disturbances and observers
- **Visualization**: plots, animations and interactive gain tuners
- **Report generation**: PDF reports with plots

### Purpose

1. Teach Python programming: classes, modules, ABCs, dataclasses
2. Introduce control theory: PID, LQR, linearization, feedback, system response
3. Introduce state estimation: KF and EKF from noisy partial measurements
4. Practice simulation: Euler/RK4 integration, history collection
5. Visualize & report results: plots, animations, PDF

### Target Audience

- Beginner to intermediate Python programmers
- Engineering students (mechanical, electrical, aerospace)
- Researchers/hobbyists testing control strategies

### Required Knowledge

- Python programming (functions, classes, modules)
- NumPy
- Mechanics & dynamics
- Control systems basics
- Optional: LaTeX

### Learning Outcomes

- Implement new systems, controllers and estimators
- Design LQR controllers from linearized models
- Simulate & visualize behavior
- Analyze system response
- Generate professional reports

### Project Structure

```
{STRUCTURE}
```
"""


def main():
    tex_path = REPORT_DIR / "PROJECT_DOC.tex"
    tex_path.write_text(latex_content)
    pdf = compile_latex(tex_path, runs=2)
    if pdf:
        print("PDF generated at:", pdf)

    md_path = REPORT_DIR / "PROJECT_DOC.md"
    md_path.write_text(markdown_content)
    print("Markdown generated at:", md_path)


if __name__ == "__main__":
    main()

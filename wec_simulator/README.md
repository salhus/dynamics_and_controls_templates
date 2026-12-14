# WEC Simulator notebook

Single-DOF wave energy converter modelled as a mass-spring-damper,
`X(s)/Fexc(s) = 1/(Ms^2 + Cs + K)` with `Fexc = A sin(wt)`.

The notebook simulates 100 s of `x(t)` and `xdot(t)`, plots the RAO, runs parametric
sweeps of M, C and K (time-domain amplitude + RAO), and ends with summary plots.

View it directly on GitHub (outputs are saved), or run it locally:

    pip install -r requirements.txt
    jupyter notebook wec_simulator.ipynb

Edit the parameters in section 1 (`M`, `C`, `K`, `A`, `omega`) and re-run all cells.

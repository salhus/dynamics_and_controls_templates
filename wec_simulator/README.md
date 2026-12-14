# WEC Simulator notebook

A heaving-buoy wave energy converter (WEC), modelled as a mass-spring-damper:
`X(s)/Fexc(s) = 1/(Ms^2 + Cs + K)`, written for engineers new to hydrodynamics and vibrations.

## Contents
- **0 Background**: the physics in plain language, plus a glossary.
- **1–4**: inputs, a 100 s simulation of `x(t)` and `xdot(t)` under `Fexc = A sin(wt)`, and the RAO.
- **5–8**: sweeps of M, C and K (time-domain amplitude, power and RAO), followed by summary plots.
- **9 Power**:
  - power in regular waves and the energy balance
  - choice of PTO damping
  - irregular sea (JONSWAP, Hs = 1 m, Tp = 6.5 s)
  - Monte-Carlo peak statistics
  - a rated (capped) generator
  - **firm average power**: the average that counts nothing above the generator rating, so it never relies on rare large waves.
- **10 Inverse design**: enter a target firm power and get the M, C and K needed, by one of three routes:
  - resize the buoy
  - add mass to the same hull
  - design map
  
  The motion is kept within a stroke limit, and every design is checked with time-domain simulation.
- **11**: assumptions, limitations and references.

Baseline buoy (r = 1 m, d = 2 m) results:
- firm average power ≈ 806 W
- median 100 s record ≈ 848 W
- peaks capped at 5 kW

## Run

    pip install -r requirements.txt
    jupyter notebook wec_simulator.ipynb

The main inputs are in §1: `T_WAVE`, `H_WAVE`, `R_BUOY`, `D_BUOY`, `C_PTO_USER` and `P_RATED`. The inputs for §10 are `P_TARGET` and `STROKE_MAX`. The full notebook runs in about 30 s.

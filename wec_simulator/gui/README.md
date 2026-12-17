# WEC simulator GUIs (standalone, no install)

There are two interactive apps, and each is a single HTML file. Download one, then double-click it to open it in a browser. Chrome, Edge, Firefox and Safari all work. You don't need Python or any other install, and the apps work offline. All of the physics runs locally in your browser.

| File | What it is | Matches |
|---|---|---|
| [`01_simple_msd.html`](01_simple_msd.html) | **Simple simulator**: mass-spring-damper with `Fexc = A sin(ωt)`. | [`01_simple_msd.ipynb`](../01_simple_msd.ipynb) |
| [`02_wec_power_and_design.html`](02_wec_power_and_design.html) | **Realistic power and design**: heaving buoy, irregular sea, rated generator, firm power, inverse design. | [`02_wec_power_and_design.ipynb`](../02_wec_power_and_design.ipynb) |

**Simple simulator (`01_simple_msd.html`)**
- Sliders for M, C, K, A, ω and the initial conditions.
- Shows x(t) and ẋ(t), and the RAO with numerical-check points.
- Has M/C/K sweeps, a summary of RAOs and a first look at power.

**Realistic power and design (`02_wec_power_and_design.html`)**
- Inputs are the buoy (r, d, ΔM), the wave (T, H) and the PTO (C_pto, rating).
- Covers regular and JONSWAP seas, and Monte-Carlo statistics of 100 s records.
- Inverse design: enter a target firm power and get M, C and K by three routes.
  - The motion stays within a stroke limit.
  - The design is checked in the time domain.

Each app has a **📖 Guide** tab that explains the ideas in plain language.

## How to download

On GitHub, open the `.html` file and click **Download raw file** (the ⬇ icon at the top right of the file view). Alternatively, clone or download the repository as a ZIP. GitHub only shows the source of an HTML file, so you need to download it and open it locally.

Each file is about 4.6 MB because the [Plotly.js](https://plotly.com/javascript/) plotting library is embedded. That is why the apps work offline.

## Tips

- Each input has a slider and a number box. You can type exact values into the box, and hover over a label for a hint.
- Plots support zoom (drag), pan, double-click to reset, and PNG export (camera icon). Some tabs also offer CSV export.
- In app 2, the Monte-Carlo and inverse-design tabs take about 1–3 s to recompute. Fewer "records" makes them faster.
- Random seeds in app 2 use a different generator from numpy. Individual records therefore differ from the notebook, but the statistics and the exact (spectral) values agree.

## Editing / rebuilding (developers)

The editable sources are in `src/`:
- `src/01_simple_msd.html` and `src/02_wec_power_and_design.html`: one page per app
- `src/common.js` and `src/common.css`: shared UI and numerics

`build.py` inlines everything into the standalone files:

    python build.py

On the first run it downloads `plotly.js-dist-min` 2.35.2 from the npm registry into `src/.cache/` (git-ignored) and verifies its SHA-256. It uses only the Python standard library.

## Licence note

Plotly.js is © Plotly, Inc. and is distributed under the MIT licence. Its licence header is kept in the embedded copy.

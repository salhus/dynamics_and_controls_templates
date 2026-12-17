// ---------- shared UI helpers ----------
const $ = (id) => document.getElementById(id);
const P = {};                       // current parameter values, keyed by control id
let onParamChange = () => {};

function addControl(parent, o) {
  // o: {id, label, unit, min, max, step, value, log, hint, fmt}
  const d = document.createElement("div"); d.className = "ctl";
  d.innerHTML = `<label for="${o.id}_n">${o.label}<small>${o.unit || ""}</small></label>
    <div class="row"><input type="range" id="${o.id}_r" min="0" max="1000" step="1">
    <input type="number" id="${o.id}_n" step="any"></div>${o.hint ? `<div class="hint">${o.hint}</div>` : ""}`;
  parent.appendChild(d);
  const r = d.querySelector("input[type=range]"), n = d.querySelector("input[type=number]");
  const toPos = (v) => o.log ? 1000 * Math.log(v / o.min) / Math.log(o.max / o.min) : 1000 * (v - o.min) / (o.max - o.min);
  const fromPos = (p) => {
    let v = o.log ? o.min * Math.pow(o.max / o.min, p / 1000) : o.min + (o.max - o.min) * p / 1000;
    if (o.step) v = Math.round(v / o.step) * o.step;
    return +v.toPrecision(4);
  };
  const set = (v, fire) => {
    P[o.id] = v; n.value = v; r.value = Math.max(0, Math.min(1000, toPos(v)));
    if (fire) onParamChange(o.id);
  };
  r.addEventListener("input", () => set(fromPos(+r.value), true));
  n.addEventListener("change", () => { const v = parseFloat(n.value); if (isFinite(v)) set(v, true); else set(P[o.id], false); });
  set(o.value, false);
  o.set = set; CONTROLS[o.id] = o;
  return o;
}
const CONTROLS = {};
const setParam = (id, v) => CONTROLS[id].set(v, true);

function debounce(fn, ms) { let h; return (...a) => { clearTimeout(h); h = setTimeout(() => fn(...a), ms); }; }

function busy(on, msg) { const b = $("busy"); b.textContent = msg || "Computing…"; b.style.display = on ? "block" : "none"; }

// run fn after the browser had a chance to paint the "busy" badge
function withBusy(msg, fn) { busy(true, msg); setTimeout(() => { try { fn(); } finally { busy(false); } }, 20); }

// tabs
let activeTab = null; const tabRenderers = {};
function initTabs(onShow) {
  document.querySelectorAll(".tabs button").forEach((b) => b.addEventListener("click", () => showTab(b.dataset.tab)));
  showTab(document.querySelector(".tabs button").dataset.tab);
}
function showTab(name) {
  activeTab = name;
  document.querySelectorAll(".tabs button").forEach((b) => b.classList.toggle("active", b.dataset.tab === name));
  document.querySelectorAll(".tab").forEach((t) => t.classList.toggle("active", t.id === "tab_" + name));
  renderActive();
}
function renderActive() { if (tabRenderers[activeTab]) tabRenderers[activeTab](); window.dispatchEvent(new Event("resize")); }

// plotting
const PCFG = { responsive: true, displaylogo: false, modeBarButtonsToRemove: ["lasso2d", "select2d"] };
const COLORS = ["#440154", "#3b528b", "#21918c", "#5ec962", "#c2b70a", "#e67e22", "#c0392b", "#7f8c8d"];
function lay(o) {
  return Object.assign({ margin: { l: 62, r: 18, t: 34, b: 44 }, font: { size: 12 }, legend: { font: { size: 11 } },
    hovermode: "x unified" }, o);
}
function plot(id, traces, layout) {
  const L = lay(layout);
  for (const k in L) if (/^[xy]axis\d*$/.test(k) && L[k].type === "log" && !L[k].exponentformat) L[k].exponentformat = "power";
  Plotly.react(id, traces, L, PCFG);
}
function downloadCSV(name, cols) {
  // cols: {header: array}
  const keys = Object.keys(cols), n = cols[keys[0]].length, rows = [keys.join(",")];
  for (let i = 0; i < n; i++) rows.push(keys.map((k) => +(+cols[k][i]).toPrecision(8)).join(","));
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([rows.join("\n")], { type: "text/csv" })); a.download = name; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
const hline = (y, color, dash, name, x0 = 0, x1 = 1) => ({ type: "line", xref: "paper", x0, x1, y0: y, y1: y, line: { color, dash: dash || "dash", width: 1.3 } });
const vline = (x, color, dash) => ({ type: "line", yref: "paper", y0: 0, y1: 1, x0: x, x1: x, line: { color, dash: dash || "dash", width: 1.3 } });

// numerics
const linspace = (a, b, n) => Array.from({ length: n }, (_, i) => a + (b - a) * i / (n - 1));
const geomspace = (a, b, n) => Array.from({ length: n }, (_, i) => a * Math.pow(b / a, i / (n - 1)));
const fmt = (v, d = 0) => (isFinite(v) ? v.toLocaleString("en-US", { maximumFractionDigits: d, minimumFractionDigits: d }) : "–");
const sig = (v, n = 4) => (isFinite(v) ? (+v.toPrecision(n)).toLocaleString("en-US", { maximumFractionDigits: 6 }) : "–");
function kpi(id, html, cls) { const e = $(id); e.innerHTML = html; e.className = "kpi" + (cls ? " " + cls : ""); }
function median(a) { const s = Float64Array.from(a).sort(); const n = s.length; return n % 2 ? s[(n - 1) / 2] : 0.5 * (s[n / 2 - 1] + s[n / 2]); }
function quantile(a, q) { const s = Float64Array.from(a).sort(); const i = q * (s.length - 1), lo = Math.floor(i); return s[lo] + (s[Math.min(lo + 1, s.length - 1)] - s[lo]) * (i - lo); }

// Brent-free robust helpers
function bisect(f, a, b, tol = 1e-10, it = 200) {
  let fa = f(a);
  for (let i = 0; i < it; i++) {
    const m = 0.5 * (a + b), fm = f(m);
    if ((fm <= 0) === (fa <= 0)) { a = m; fa = fm; } else b = m;
    if (Math.abs(b - a) <= tol * Math.max(1, Math.abs(m))) break;
  }
  return 0.5 * (a + b);
}
function goldenMax(f, a, b, tol = 1e-6) {
  const g = (Math.sqrt(5) - 1) / 2; let c = b - g * (b - a), d = a + g * (b - a), fc = f(c), fd = f(d);
  while (Math.abs(b - a) > tol) {
    if (fc > fd) { b = d; d = c; fd = fc; c = b - g * (b - a); fc = f(c); }
    else { a = c; c = d; fc = fd; d = a + g * (b - a); fd = f(d); }
  }
  return 0.5 * (a + b);
}
// error function (W. J. Cody-quality rational approx is overkill; this is accurate to ~1.2e-7)
function erfc(x) {
  const z = Math.abs(x), t = 1 / (1 + 0.5 * z);
  const r = t * Math.exp(-z * z - 1.26551223 + t * (1.00002368 + t * (0.37409196 + t * (0.09678418 + t * (-0.18628806 +
    t * (0.27886807 + t * (-1.13520398 + t * (1.48851587 + t * (-0.82215223 + t * 0.17087277)))))))));
  return x >= 0 ? r : 2 - r;
}
const erf = (x) => 1 - erfc(x);
// deterministic PRNG (mulberry32) so a "seed" always gives the same sea
function rng(seed) { let a = (seed >>> 0) + 0x9e3779b9; return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

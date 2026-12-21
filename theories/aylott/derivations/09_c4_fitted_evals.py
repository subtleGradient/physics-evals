"""09. Munich, Delft and Innsbruck computed by C4 alone, with the calibration fits done the way the Bend
implementation will do them (closed-form profile where a parameter enters linearly, Gauss-Newton /
Levenberg-Marquardt with derivatives from the moving-breakpoint rule), in float64 and in float32.

Every correlation is c4_core.string_circle: the clamp-and-transport chain over both clamping orders, each
probability an exact arc integral (sums of sines at breakpoints).  A1: E = V * E_chain (a broken string is two
free ends, whose product averages to zero, computed: ends_alone).  The predictions are compared with v0.1's
answers (C3, c4_baseline_v01.json) and scored against the eval's targets as the harness does (independent
gaussian errors), to state the expected verdicts.  The fits read only the calibration part of each request.
Run: python3 derivations/09_c4_fitted_evals.py   (calls ./pe dev-data for the requests)
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
from c4_core import string_circle  # noqa: E402

BASE = json.loads((HERE / "c4_baseline_v01.json").read_text())["evals"]
DEG = math.pi / 180.0


def cases(eval_id):
    out = subprocess.run([sys.executable, str(ROOT / "pe"), "dev-data", eval_id], capture_output=True, text=True,
                         check=True, cwd=ROOT)
    return json.loads(out.stdout)["cases"]


# ---- Munich (and Delft): E = V * chain(alpha, beta + eta), spin: the phase-circle angle is the spin angle -------

def munich_model(inp, V, eta, dt):
    a = np.array([x * DEG for x in inp["alice_angles_deg"] for _ in inp["bob_angles_deg"]], dtype=dt)
    b = np.array([(y + eta) * DEG for _ in inp["alice_angles_deg"] for y in inp["bob_angles_deg"]], dtype=dt)
    E, _, dB = string_circle(a, b, inp["state"], dt)
    return dt(V) * E, E, dt(V) * dB * dt(DEG)             # prediction, dE/dV, dE/deta (per degree)


def fit_munich(cal, dt):
    inp = cal["inputs"]
    y = np.asarray(cal["targets"]["correlators"], dtype=dt)
    w = 1 / np.asarray(cal["sigma"]["correlators"], dtype=dt) ** 2
    best = None
    for eta in np.arange(-180.0, 180.0, 1.0):              # profile: V enters linearly, closed form
        _, I, _ = munich_model(inp, 1.0, eta, dt)
        V = float(np.clip(np.sum(w * y * I) / np.sum(w * I * I), 0.0, 1.0))
        cost = float(np.sum(w * (V * I - y) ** 2))
        if best is None or cost < best[0]:
            best = (cost, V, eta)
    _, V, eta = best
    lam = 1e-3
    for _ in range(50):                                     # Levenberg-Marquardt on (V, eta), analytic Jacobian
        f, dV, de = munich_model(inp, V, eta, dt)
        J = np.stack([dV, de], axis=1).astype(dt)
        r = (f - y).astype(dt)
        A = (J.T * w) @ J
        g = (J.T * w) @ r
        step = np.linalg.solve(A + dt(lam) * np.diag(np.diag(A)), -g)
        nV, ne = float(np.clip(V + step[0], 0.0, 1.0)), eta + float(step[1])
        if float(np.sum(w * (munich_model(inp, nV, ne, dt)[0] - y) ** 2)) <= float(np.sum(w * r * r)):
            V, eta, lam = nV, ne, lam / 3
        else:
            lam *= 5
    f, dV, de = munich_model(inp, V, eta, dt)
    J = np.stack([dV, de], axis=1)
    cov = np.linalg.inv((J.T * w) @ J)
    return V, eta, cov, float(np.sum(w * (f - y) ** 2))


def munich_and_delft(dt):
    out = {}
    for case in cases("quantum/bell-atoms-munich-2016"):
        V, eta, cov, chi2c = fit_munich(case["calibration"], dt)
        pred, dV, de = munich_model(case["inputs"], V, eta, dt)
        J = np.stack([dV, de], axis=1)
        sig = np.sqrt(np.einsum("ij,jk,ik->i", J, cov, J))
        out[case["id"]] = dict(pred=pred.astype(float), sigma=sig, V=V, eta=eta, cal_chi2=chi2c,
                               target=np.array(case["targets"]["correlators"]), err=np.array(case["sigma"]["correlators"]))
    delft = cases("quantum/bell-spins-delft-2015")[0]
    pred, _, _ = munich_model(delft["inputs"], 1.0, 0.0, dt)
    out["delft"] = dict(pred=pred.astype(float), target=np.array(delft["targets"]["correlators"]),
                        err=np.array(delft["sigma"]["correlators"]))
    return out


# ---- Innsbruck: E_ij(U) = c g_i h_j chain(2(u_i + k U), 2 w_j), w_0 = 0; x = k, u0, u1, w1, c, gx, gy -------------

PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def scan(x, U, dt):
    k, u0, u1, w1, c, gx, gy = [dt(v) for v in x]
    U = np.asarray(U, dtype=dt)
    rows, jac = [], []
    for i, j in PAIRS:
        u, w = (u0, u1)[i], (dt(0), w1)[j]
        con = c * (gx if i else dt(1)) * (gy if j else dt(1))
        E, dA, dB = string_circle(dt(2) * (u + k * U), dt(2) * w + np.zeros_like(U), "psi_minus", dt)
        rows.append(con * E)
        J = np.zeros((len(U), 7), dtype=dt)
        J[:, 0] = con * dA * dt(2) * U
        J[:, 1 + i] = con * dA * dt(2)
        if j:
            J[:, 3] = con * dB * dt(2)
        J[:, 4] = con / c * E
        if i:
            J[:, 5] = con / gx * E
        if j:
            J[:, 6] = con / gy * E
        jac.append(J)
    return np.concatenate(rows), np.concatenate(jac)


LO = np.array([-np.inf] * 4 + [0.0, 0.0, 0.0])
HI = np.array([np.inf] * 4 + [1.0, 2.0, 2.0])


def fit_innsbruck(cal, dt):
    U = np.asarray(cal["inputs"]["bias_voltage_v"], dtype=float)
    y = np.concatenate([np.asarray(cal["targets"][f"e_{i}{j}"], dtype=float) for i, j in PAIRS]).astype(dt)
    w = (1 / np.concatenate([np.asarray(cal["sigma"][f"e_{i}{j}"], dtype=float) for i, j in PAIRS]) ** 2).astype(dt)
    span, q = float(U.max() - U.min()), math.pi / 2
    starts = [np.array([turns * 2 * math.pi / span, u0, u0 + du, w1, 0.9, 1.0, 1.0])
              for turns in np.arange(0.25, 3.01, 0.25) for u0 in np.arange(0.0, 4 * q, q / 2)
              for du in (q, -q) for w1 in (q, -q)]                          # v0.1's grid of starts
    cost = lambda x: float(np.sum(w * (scan(x, U, dt)[0] - y) ** 2))       # noqa: E731
    x = min(starts, key=cost)
    lam = 1e-3
    for _ in range(200):
        f, J = scan(x, U, dt)
        r = f - y
        A = (J.T * w) @ J
        g = (J.T * w) @ r
        step = np.linalg.solve(A + dt(lam) * np.diag(np.diag(A)), -g).astype(float)
        nx = np.clip(x + step, LO, HI)
        if cost(nx) <= float(np.sum(w * r * r)):
            x, lam = nx, max(lam / 3, 1e-9)
            if np.max(np.abs(step)) < 1e-10:
                break
        else:
            lam *= 5
    return x, cost(x)


def innsbruck(dt):
    case = cases("quantum/bell-photons-innsbruck-1998")[0]
    x, c = fit_innsbruck(case["calibration"], dt)
    f, _ = scan(x, case["inputs"]["bias_voltage_v"], dt)
    tgt = np.concatenate([case["targets"][f"e_{i}{j}"] for i, j in PAIRS])
    err = np.concatenate([case["sigma"][f"e_{i}{j}"] for i, j in PAIRS])
    return dict(x=x, cal_chi2=c, pred=f.astype(float), target=tgt, err=err)


def main():
    r64, r32 = munich_and_delft(np.float64), munich_and_delft(np.float32)
    base_m = BASE["quantum/bell-atoms-munich-2016"]["answers"]
    print("Munich: A1 fitted to the Psi+ calibration (profile in V, LM in (V, eta)); Psi- predicted")
    chi2 = 0.0
    for cid in ("run-2016-04-15", "run-2016-06-14"):
        a, b = r64[cid], r32[cid]
        base = np.array(base_m[cid]["correlators"])
        z = (a["pred"] - a["target"]) / a["err"]
        chi2 += float(np.sum(z ** 2))
        print(f"   {cid}: V = {a['V']:.6f} eta = {a['eta']:+.4f} deg (cal chi2 {a['cal_chi2']:.3f})  pred {np.round(a['pred'], 6)}"
              f"  sigma {np.round(a['sigma'], 4)}")
        print(f"      |f64 - v0.1| = {np.max(np.abs(a['pred'] - base)):.1e}   |f32 - f64| = {np.max(np.abs(b['pred'] - a['pred'])):.1e}"
              f"   z = {np.round(z, 2)}")
    print(f"   chi2 = {chi2:.3f} / 8 (v0.1: {BASE['quantum/bell-atoms-munich-2016']['chi2']:.3f}); PASS needs p >= 0.0027 "
          f"(chi2 <= 23.6 for 8 dof)")
    d = r64["delft"]
    z = (d["pred"] - d["target"]) / d["err"]
    print(f"Delft: pred {np.round(d['pred'], 6)}  |f64 - v0.1| = "
          f"{np.max(np.abs(d['pred'] - np.array(BASE['quantum/bell-spins-delft-2015']['answers']['delft-2015']['correlators']))):.1e}"
          f"  |f32 - f64| = {np.max(np.abs(r32['delft']['pred'] - d['pred'])):.1e}  chi2 = {np.sum(z ** 2):.3f} / 4")
    i64, i32 = innsbruck(np.float64), innsbruck(np.float32)
    base_i = BASE["quantum/bell-photons-innsbruck-1998"]["answers"]["scanblue1"]
    base = np.concatenate([base_i[f"e_{i}{j}"] for i, j in PAIRS])
    z = (i64["pred"] - i64["target"]) / i64["err"]
    print("Innsbruck: 7 numbers fitted to the calibration rows (v0.1's grid of starts, then LM with analytic Jacobian)")
    print(f"   x = {np.round(i64['x'], 6)}  cal chi2 = {i64['cal_chi2']:.3f}")
    print(f"   |f64 - v0.1| = {np.max(np.abs(i64['pred'] - base)):.1e}   |f32 - f64| = {np.max(np.abs(i32['pred'] - i64['pred'])):.1e}"
          f"  (f32 fit: cal chi2 {i32['cal_chi2']:.3f})")
    print(f"   chi2 = {np.sum(z ** 2):.3f} / 84 (v0.1: {BASE['quantum/bell-photons-innsbruck-1998']['chi2']:.3f}), max |z| = {np.max(np.abs(z)):.2f}")


if __name__ == "__main__":
    main()

"""SPARC rotation curves, point by point, test half.

For each galaxy the theory is asked for the circular velocity at the measured
radii, given the Newtonian accelerations of the observed gas, stellar disc and
bulge.  The observed velocities are compared with Gaussian errors

    sigma^2 = errV^2 + (FLOOR * Vobs)^2 .

Five nuisance parameters of the measurement are profiled for every galaxy and
every theory alike, each with a Gaussian prior (see SOURCES.md for the widths):

    ln(D/D0)        distance: radii scale as D, baryonic masses as D^2, the
                    Newtonian accelerations at the scaled radii are unchanged;
    i - i0          inclination: Vobs was deprojected with sin(i0);
    ln(Y_disk/0.5), ln(Y_bulge/0.7)   stellar mass-to-light ratios at 3.6 micron;
    ln(Y_gas)       HI flux calibration.

The profile is one Gauss-Newton step from the catalogue values (finite
differences of the theory's answer), clipped to three prior sigmas, and the
chi-squared is then evaluated exactly at that point, priors included; it is
never worse than at the catalogue values.  This is an upper bound on the
profiled chi-squared and is tight for theories near the data.

A sixth nuisance is common to all galaxies: a shift of every stellar
mass-to-light ratio (the normalisation of the population-synthesis scale),
with its own Gaussian prior.  It is profiled by one joint Gauss-Newton step
for the shift and all per-galaxy nuisances, again followed by an exact
evaluation; the smaller of the two chi-squared values (with and without the
common shift) is the score.

A theory's free parameters with 'scope: object' and a name starting with
'halo_' or 'galaxy_' are fitted for each galaxy inside their declared prior
ranges (coarse scan, then bounded least squares), with the nuisances profiled
at every step.  They are counted in Score.k_local.
"""
import math

import numpy as np
from astropy import constants as astro
from scipy import optimize

from pe import constants
from pe.evals import Eval as Base, Request, Score

KPC = astro.kpc.value                                   # m
MSUN = astro.GM_sun.value / constants.CODATA["G"][0]    # kg, from the IAU nominal G M_sun and the harness G
KMS = 1.0e3
CAP = "galaxy.rotation_curve"


class Galaxy:
    pass


class Eval(Base):
    UPS_DISK, UPS_BULGE, HELIUM = 0.5, 0.7, 1.33
    FLOOR = 0.05                      # fractional velocity error added in quadrature (see SOURCES.md)
    SIGMA_LN_UPS = 0.1 * math.log(10.0)   # 0.1 dex galaxy-to-galaxy scatter of the stellar mass-to-light ratio
    SIGMA_LN_UPS_COMMON = 0.1 * math.log(10.0)   # 0.1 dex on the common normalisation of the stellar mass scale
    SIGMA_LN_GAS = 0.1                # 10 % HI flux calibration
    CLIP = 3.0                        # nuisances stay within this many prior sigmas
    STEP = 0.02                       # finite-difference step in the logarithmic nuisances
    SCAN = 6                          # coarse scan: SCAN^k points for k object parameters (at most 4 parameters)

    def load(self):
        rows = {}
        for line in self.data_path("curves.txt").read_text().splitlines():
            if line.strip() and not line.startswith("#"):
                f = line.split()
                rows.setdefault(f[0], []).append([float(x) for x in f[1:]])
        self.galaxies = []
        for line in self.data_path("galaxies.txt").read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            f = line.split()
            g = Galaxy()
            g.name = f[0]
            D, eD, inc, einc, L, Lbul, MHI = (float(f[i]) for i in (1, 2, 4, 5, 6, 7, 8))
            a = np.array(rows[g.name])
            R, V, eV, Vgas, Vdisk, Vbul = a.T
            g.r = R * KPC
            g.v_obs, g.err = V, eV                                        # km/s
            g.sigma = np.sqrt(eV ** 2 + (self.FLOOR * V) ** 2)
            unit = KMS ** 2 / g.r                                         # (km/s)^2 / kpc  ->  m/s^2
            g.g_gas = Vgas * np.abs(Vgas) * unit
            g.g_disk1 = Vdisk * np.abs(Vdisk) * unit                      # at M/L = 1
            g.g_bulge1 = Vbul * np.abs(Vbul) * unit
            g.m_gas = self.HELIUM * MHI * 1.0e9 * MSUN
            g.l_disk, g.l_bulge = (L - Lbul) * 1.0e9 * MSUN, Lbul * 1.0e9 * MSUN   # luminosities times M_sun/L_sun
            g.has_bulge = bool(np.any(Vbul != 0.0))
            g.inc = math.radians(inc)
            g.prior = np.array([eD / D, self.SIGMA_LN_UPS, self.SIGMA_LN_UPS if g.has_bulge else 0.0,
                                self.SIGMA_LN_GAS, math.radians(einc)])
            self.galaxies.append(g)
        self.y = np.concatenate([g.v_obs for g in self.galaxies])
        self.sigma = np.concatenate([g.sigma for g in self.galaxies])
        self._fits = {}

    # -- the question for one galaxy at given nuisances -----------------------------------------------------
    def _inputs(self, g, theta=(0.0, 0.0, 0.0, 0.0, 0.0)):
        ln_d, ln_disk, ln_bulge, ln_gas = theta[:4]
        ups_d, ups_b, gas = self.UPS_DISK * math.exp(ln_disk), self.UPS_BULGE * math.exp(ln_bulge), math.exp(ln_gas)
        return {"r": g.r * math.exp(ln_d), "g_gas": gas * g.g_gas, "g_disk": ups_d * g.g_disk1,
                "g_bulge": ups_b * g.g_bulge1,
                "M_bar": math.exp(2.0 * ln_d) * (gas * g.m_gas + ups_d * g.l_disk + ups_b * g.l_bulge)}

    def requests(self):
        return [Request(g.name, CAP, **self._inputs(g)) for g in self.galaxies]

    def model(self, answers):
        return np.concatenate([np.asarray(answers[g.name]["v_circ"], dtype=float) / KMS for g in self.galaxies])

    def _velocity(self, theory, g, theta, extra):
        """Velocity the catalogue would list (deprojected with the catalogue inclination), km/s."""
        v = np.asarray(theory.call(CAP, self._inputs(g, theta), extra)["v_circ"], dtype=float) / KMS
        return v * math.sin(g.inc + theta[4]) / math.sin(g.inc)

    def _linearise(self, theory, g, extra=None):
        """Prediction at the catalogue values and its derivatives with respect to the five nuisances."""
        zero = np.zeros(5)
        v0 = self._velocity(theory, g, zero, extra)
        J = np.zeros((v0.size, 5))
        if np.all(np.isfinite(v0)):
            for k in range(5):
                if g.prior[k] <= 0.0:
                    continue
                if k == 4:
                    J[:, k] = v0 / math.tan(g.inc)
                else:
                    step = zero.copy()
                    step[k] = self.STEP
                    J[:, k] = (self._velocity(theory, g, step, extra) - v0) / self.STEP
        return v0, J

    @staticmethod
    def _normal(g, v0, J):
        """Pieces of the ridge normal equations for one galaxy: active nuisances, whitened residual,
        N = J^T W J + prior, b = J^T W r, and the whitened response to a common stellar shift."""
        active = np.flatnonzero(g.prior > 0.0)
        r = (g.v_obs - v0) / g.sigma
        A = J[:, active] / g.sigma[:, None]
        N = A.T @ A + np.diag(1.0 / g.prior[active] ** 2)
        common = (J[:, 1] + J[:, 2]) / g.sigma
        return active, r, N, A.T @ r, A.T @ common, float(common @ common), float(common @ r)

    def _residuals(self, theory, g, extra=None, linear=None):
        """One clipped Gauss-Newton step in this galaxy's nuisances, then the exact residuals there."""
        v0, J = linear if linear is not None else self._linearise(theory, g, extra)
        r0 = np.concatenate([(g.v_obs - v0) / g.sigma, np.zeros(5)])
        if not np.all(np.isfinite(v0)):
            return np.full(r0.size, np.inf)
        if not np.all(np.isfinite(J)):
            return r0
        active, _, N, b, *_ = self._normal(g, v0, J)
        theta = np.zeros(5)
        theta[active] = np.clip(np.linalg.solve(N, b), -self.CLIP * g.prior[active], self.CLIP * g.prior[active])
        return self._at(theory, g, theta, np.zeros(5), extra, r0)

    def _at(self, theory, g, theta, common, extra, r0):
        """Exact whitened residuals at nuisances theta (+ a shift 'common' that carries no per-galaxy prior)."""
        shifted = theta + common
        shifted[4] = min(max(shifted[4], math.radians(5.0) - g.inc), math.radians(90.0) - g.inc)
        v1 = self._velocity(theory, g, shifted, extra)
        scale = np.where(g.prior > 0.0, g.prior, 1.0)
        r1 = np.concatenate([(g.v_obs - v1) / g.sigma, np.where(g.prior > 0.0, theta / scale, 0.0)])
        if np.all(np.isfinite(r1)) and r1 @ r1 <= r0 @ r0:
            return r1
        return r0

    def _joint(self, theory, linear, extras):
        """Chi-squared when, in addition, all stellar mass-to-light ratios share a common shift (the
        normalisation of the population-synthesis scale) with its own Gaussian prior: one joint
        Gauss-Newton step for the shift and every galaxy's nuisances (solved by eliminating each
        galaxy's block), then exact evaluation."""
        pieces = []
        numerator, denominator = 0.0, 1.0 / self.SIGMA_LN_UPS_COMMON ** 2
        for g, (v0, J) in zip(self.galaxies, linear):
            if not (np.all(np.isfinite(v0)) and np.all(np.isfinite(J))):
                return float("inf"), 0.0, None
            active, r, N, b, c, d, e = self._normal(g, v0, J)
            Nb, Nc = np.linalg.solve(N, b), np.linalg.solve(N, c)
            numerator += e - c @ Nb
            denominator += d - c @ Nc
            pieces.append((active, Nb, Nc))
        bound = self.CLIP * self.SIGMA_LN_UPS_COMMON
        shift = float(np.clip(numerator / denominator, -bound, bound))
        total, predicted = (shift / self.SIGMA_LN_UPS_COMMON) ** 2, []
        for g, (v0, J), (active, Nb, Nc), extra in zip(self.galaxies, linear, pieces, extras):
            theta = np.zeros(5)
            theta[active] = np.clip(Nb - Nc * shift, -self.CLIP * g.prior[active], self.CLIP * g.prior[active])
            common = np.array([0.0, shift, shift if g.has_bulge else 0.0, 0.0, 0.0])
            r = self._at(theory, g, theta, common, extra, np.full(v0.size + 5, np.inf))
            total += float(r @ r)
            predicted.append(g.v_obs - r[:v0.size] * g.sigma)
        return total, shift, predicted

    # -- per-object parameters ---------------------------------------------------------------------------------
    @staticmethod
    def _from_unit(parameters, u):
        out = {}
        for p, ui in zip(parameters, u):
            ui = min(max(float(ui), 0.0), 1.0)
            out[p.name] = math.exp(math.log(p.lo) + ui * (math.log(p.hi) - math.log(p.lo))) if p.log \
                else p.lo + ui * (p.hi - p.lo)
        return out

    def _fit_galaxy(self, theory, g, parameters, cached):
        def residuals(u):
            r = self._residuals(theory, g, self._from_unit(parameters, u))
            return np.where(np.isfinite(r), r, 1.0e6)

        k = len(parameters)
        starts = []
        if cached is not None:
            u_old, chi2_old = cached
            r = residuals(u_old)
            if math.isclose(float(r @ r), chi2_old, rel_tol=1.0e-9, abs_tol=1.0e-12):
                return u_old, chi2_old                      # the theory answers as before: keep the fit
            starts = [u_old]
        else:
            axis = (np.arange(self.SCAN) + 0.5) / self.SCAN
            grid = np.array(np.meshgrid(*([axis] * k), indexing="ij")).reshape(k, -1).T
            scored = sorted(((float(np.sum(residuals(u) ** 2)), tuple(u)) for u in grid))
            starts = [np.array(u) for _, u in scored[:2]]
        best = None
        for u0 in starts:
            result = optimize.least_squares(residuals, u0, bounds=(np.zeros(k), np.ones(k)), method="trf",
                                            diff_step=1.0e-3, xtol=1.0e-6, ftol=1.0e-8, max_nfev=60)
            chi2 = float(2.0 * result.cost)
            if best is None or chi2 < best[1]:
                best = (result.x, chi2)
        return best

    # -- scoring ---------------------------------------------------------------------------------------------------
    def evaluate_theory(self, theory, which="all"):
        parameters = [p for p in theory.object_parameters() if p.name.startswith(("halo_", "galaxy_"))]
        if len(parameters) > 4:
            raise ValueError(f"{self.id}: at most 4 per-galaxy parameters are supported, {theory.label} declares "
                             f"{len(parameters)}")
        cache = self._fits.setdefault(theory.label, {}) if parameters else {}
        total, per_point, fitted, linear, extras, predicted = 0.0, [], {}, [], [], []
        for g in self.galaxies:
            extra = None
            if parameters:
                u, _ = self._fit_galaxy(theory, g, parameters, cache.get(g.name))
                extra = self._from_unit(parameters, u)
                fitted[g.name] = extra
            linear.append(self._linearise(theory, g, extra))
            r = self._residuals(theory, g, extra, linear[-1])
            chi2 = float(r @ r)
            if parameters:
                cache[g.name] = (u, chi2)
            extras.append(extra)
            total += chi2
            per_point.append(chi2 / g.v_obs.size)
            predicted.append(g.v_obs - r[:g.v_obs.size] * g.sigma)
        n = int(self.y.size)
        if not math.isfinite(total):
            return Score(float("inf"), n, info={"reason": "non-finite prediction"})
        joint, shift, predicted_joint = self._joint(theory, linear, extras)
        # the prediction behind the score (nuisances at their profiled values), for 'pe explain'
        self.last_model = np.concatenate(predicted_joint if joint < total else predicted)
        self.last_index = np.arange(n)
        order = np.argsort(per_point)[::-1]
        info = {"galaxies": len(self.galaxies), "error_floor": self.FLOOR,
                "chi2_without_common_shift": total, "chi2_with_common_shift": joint,
                "common_ln_mass_to_light_shift": shift if joint < total else 0.0,
                "median_chi2_per_point_per_galaxy": float(np.median(per_point)),
                "worst_galaxies": {self.galaxies[i].name: round(float(per_point[i]), 2) for i in order[:5]}}
        total = min(total, joint)
        if parameters:
            info["object_parameters"] = [p.name for p in parameters]
            info["median_object_parameters"] = {p.name: float(np.median([fitted[g.name][p.name] for g in self.galaxies]))
                                                for p in parameters}
        return Score(total, n, k_local=len(parameters) * len(self.galaxies), info=info)

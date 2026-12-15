// Nordstrom's second theory of gravity.  A theory in this suite is any program that
// answers the line protocol of SPEC.md; this one is plain Node.js with no dependencies.
//
// Physics: the metric is g = phi^2 eta with box(phi) = 0 in vacuum.  Outside a point mass
// phi = 1 - U, U = mu / (r c^2), so the line element is
//     (1 - U)^2 (-c^2 dt^2 + dr^2 + r^2 dOmega^2).
"use strict";
const readline = require("readline");

const each = (x, f) => (Array.isArray(x) ? x.map(f) : f(x));

const capabilities = {
  // Deviations of all three metric functions from 1 are (1 - U)^2 - 1 = U (U - 2).
  "gravity.static_metric": (ctx, { mu, r }) => {
    const c = ctx.c("c");
    const d = each(r, (ri) => { const U = mu / (ri * c * c); return U * (U - 2); });
    return { dA: d, dB: d, dC: d };
  },
  // Expanding (1 - U)^2: g_00 = -1 + 2U - U^2, g_ij = (1 - 2U) delta_ij.  Lorentz invariant: no preferred frame.
  "gravity.ppn": () => ({ gamma: -1, beta: 1 / 2, alpha1: 0, alpha2: 0, alpha3: 0, xi: 0 }),
  // A metric theory: all test bodies follow the same geodesics.
  "gravity.free_fall.composition": (ctx, { Z1 }) => ({ eotvos: each(Z1, () => 0) }),
  // The scalar field obeys the flat-space wave equation: waves travel at c,
  "gw.propagation.lag": (ctx, { f }) => ({ lag: each(f, () => 0) }),
  // and a scalar has helicity 0 only.
  "gw.polarizations": () => ({ tensor: 0, vector: 0, scalar: 1 }),
  // Special relativity holds locally.
  "relativity.light_speed_anisotropy": (ctx, { v }) => ({ anisotropy: each(v, () => 0) }),
  "relativity.time_dilation": (ctx, { v }) => {
    const c = ctx.c("c");
    return { deficit: each(v, (vi) => { const b2 = (vi / c) ** 2; return b2 / (1 + Math.sqrt(1 - b2)); }) };
  },
  "relativity.vacuum_dispersion": (ctx, { E }) => ({ delay_per_length: each(E, () => 0) }),
};

function handle(message) {
  if (message.op === "hello") return { ok: true, protocol: 1, capabilities: Object.keys(capabilities).sort() };
  if (message.op === "call") {
    const f = capabilities[message.cap];
    if (!f) return { ok: false, kind: "declined", error: "capability " + message.cap + " not implemented" };
    const used = new Set();
    const ctx = { c: (name) => { used.add(name); return message.const[name]; } };
    try {
      return { ok: true, outputs: f(ctx, message.inputs || {}), used_const: [...used].sort(), used_params: [] };
    } catch (error) {
      return { ok: false, kind: "error", error: String(error) };
    }
  }
  return { ok: false, kind: "error", error: "unknown op" };
}

readline.createInterface({ input: process.stdin, terminal: false }).on("line", (line) => {
  if (!line.trim()) return;
  const message = JSON.parse(line);
  if (message.op === "bye") process.exit(0);
  process.stdout.write(JSON.stringify(handle(message)) + "\n");
});

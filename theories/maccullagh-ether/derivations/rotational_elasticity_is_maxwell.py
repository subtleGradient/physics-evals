#!/usr/bin/env python3
"""MacCullagh's rotationally elastic medium obeys Maxwell's vacuum equations: a machine check.

    python3 theories/maccullagh-ether/derivations/rotational_elasticity_is_maxwell.py

The medium: a continuum with displacement field u(x, t), inertia rho per unit volume, and a stored
energy that depends only on the ROTATION of its elements, not on their change of shape or volume:

    L = (rho / 2) |du/dt|^2 - (kappa / 2) |curl u|^2 .                (MacCullagh 1839)

Checked below with sympy, for arbitrary smooth u:

  1. the Euler-Lagrange equations of L are   rho d^2u/dt^2 = -kappa curl curl u ;
  2. with FitzGerald's dictionary (1880)
         D = curl u ,   H = du/dt ,   E = kappa D ,   B = rho H
     the equation of motion is Faraday's law, dB/dt = -curl E, and the identity d(curl u)/dt =
     curl(du/dt) is the Ampere-Maxwell law without current, dD/dt = curl H; div D = 0 identically,
     and d(div B)/dt = 0 follows from the equation of motion;
  3. the constitutive constants are 1/epsilon = kappa and mu = rho, so waves travel at
     c = sqrt(kappa / rho) whatever their wavelength: a plane wave exp(i(k.x - w t)) solves the
     equation iff it is transverse and w^2 = (kappa / rho) k^2 exactly (no dispersion: the
     energy has no length in it);
  4. the elastic energy density (rho |du/dt|^2 + kappa |curl u|^2)/2 is (B.H + E.D)/2, and its
     flux obeys d(energy)/dt + div(E x H) = 0 on solutions: Poynting's theorem.

Nothing here says what matter is.  See the README for what Larmor added.
"""
import sympy as sp

x, y, z, t = sp.symbols("x y z t", real=True)
rho, kappa = sp.symbols("rho kappa", positive=True)
X = (x, y, z)
u = sp.Matrix([sp.Function(f"u{i}")(x, y, z, t) for i in "xyz"])


def curl(field):
    return sp.Matrix([sp.diff(field[2], y) - sp.diff(field[1], z), sp.diff(field[0], z) - sp.diff(field[2], x),
                      sp.diff(field[1], x) - sp.diff(field[0], y)])


def div(field):
    return sum(sp.diff(field[i], X[i]) for i in range(3))


def check(label, expression):
    zero = sp.simplify(sp.Matrix([expression]) if not isinstance(expression, sp.MatrixBase) else expression)
    assert zero == sp.zeros(*zero.shape), f"{label}: {zero}"
    print(f"ok   {label}")


def main():
    velocity = u.diff(t)
    rotation = curl(u)
    lagrangian = rho / 2 * velocity.dot(velocity) - kappa / 2 * rotation.dot(rotation)

    # 1. Euler-Lagrange: d/dt dL/d(u_t) + sum_j d/dx_j dL/d(u_,j) - dL/du = 0
    motion = []
    for component in u:
        expression = sp.diff(sp.diff(lagrangian, sp.diff(component, t)), t) - sp.diff(lagrangian, component)
        for coordinate in X:
            expression += sp.diff(sp.diff(lagrangian, sp.diff(component, coordinate)), coordinate)
        motion.append(expression)
    motion = sp.Matrix(motion)
    check("Euler-Lagrange equations are  rho u_tt + kappa curl curl u = 0", motion - (rho * u.diff(t, 2) + kappa * curl(curl(u))))

    # 2. FitzGerald's dictionary
    D, H = rotation, velocity
    E, B = kappa * D, rho * H
    check("Faraday:  dB/dt + curl E  is the equation of motion", B.diff(t) + curl(E) - motion)
    check("Ampere-Maxwell without current:  dD/dt - curl H = 0  identically", D.diff(t) - curl(H))
    check("div D = 0 identically", div(D))
    check("d(div B)/dt = div(equation of motion): zero on solutions", sp.diff(div(B), t) - div(motion))

    # 3. plane waves
    k1, k2, k3, w = sp.symbols("k1 k2 k3 omega", real=True)
    a = sp.Matrix(sp.symbols("a1 a2 a3"))
    k = sp.Matrix([k1, k2, k3])
    phase = sp.exp(sp.I * (k1 * x + k2 * y + k3 * z - w * t))
    wave = a * phase
    residual = sp.simplify((rho * wave.diff(t, 2) + kappa * curl(curl(wave))) / phase)
    # residual = -rho w^2 a + kappa (k^2 a - k (k.a)): vanishes iff a is transverse and w^2 = (kappa/rho) k^2
    check("plane wave: residual is  -rho w^2 a + kappa (k^2 a - k (k.a))", residual - (-rho * w ** 2 * a + kappa * (k.dot(k) * a - k * k.dot(a))))
    transverse = sp.Matrix([k2, -k1, 0])                      # one amplitude with k.a = 0
    check("transverse wave solves it with  w^2 = (kappa / rho) k^2  for every k",
          (-rho * w ** 2 * transverse + kappa * k.dot(k) * transverse).subs(w ** 2, kappa / rho * k.dot(k)))
    longitudinal = (-rho * w ** 2 * k + kappa * (k.dot(k) * k - k * k.dot(k)))
    check("longitudinal amplitude: residual is -rho w^2 k, so w = 0 (no compression wave)", longitudinal + rho * w ** 2 * k)

    # 4. energy and Poynting flux
    energy = rho / 2 * velocity.dot(velocity) + kappa / 2 * rotation.dot(rotation)
    check("energy density = (B.H + E.D)/2", energy - (B.dot(H) + E.dot(D)) / 2)
    flux = E.cross(H)
    # d(energy)/dt + div(E x H) = (du/dt) . (equation of motion)
    check("d(energy)/dt + div(E x H) = u_t . (equation of motion): zero on solutions", sp.diff(energy, t) + div(flux) - velocity.dot(motion))
    print("\nMacCullagh's medium with  1/epsilon = kappa,  mu = rho,  c^2 = kappa/rho  obeys Maxwell's vacuum equations.")


if __name__ == "__main__":
    main()

"""Coefficients of the polynomial junction P7(r) = A + B r + ... + H r^7.

P7 and its first three derivatives match Lennard-Jones at rp
and vanish at rc: 8 conditions, 8 coefficients.
Same formulas as the course file poly7.py, with common factors collected.
"""


def poly7_coefficients(eps, sig, rc, rp):
    """Return (A, B, C, D, E, F, G, H), in eV/Angstrom^k for k = 0, ..., 7."""
    s6, p6 = sig**6, rp**6
    k = 4 * eps * s6 / ((rc - rp) ** 7 * rp**15)  # factor common to all terms

    A = k * rc**4 * rp**3 * (
        2 * p6 * (-42*rc**3 + 182*rc**2*rp - 273*rc*rp**2 + 143*rp**3)
        + s6 * (455*rc**3 - 1729*rc**2*rp + 2223*rc*rp**2 - 969*rp**3))

    B = 4 * k * rc**3 * rp**2 * (
        p6 * (54*rc**4 - 154*rc**3*rp + 351*rc*rp**3 - 286*rp**4)
        + s6 * (-315*rc**4 + 749*rc**3*rp + 171*rc**2*rp**2
                - 1539*rc*rp**3 + 969*rp**4))

    C = 3 * k * rc**2 * rp * (
        p6 * (-63*rc**5 - 7*rc**4*rp + 665*rc**3*rp**2
              - 975*rc**2*rp**3 - 52*rc*rp**4 + 572*rp**5)
        + 2 * s6 * (195*rc**5 + 91*rc**4*rp - 1781*rc**3*rp**2
                    + 1995*rc**2*rp**3 + 399*rc*rp**4 - 969*rp**5))

    D = 4 * k * rc * (
        p6 * (14*rc**6 + 126*rc**5*rp - 420*rc**4*rp**2 - 90*rc**3*rp**3
              + 1105*rc**2*rp**4 - 624*rc*rp**5 - 286*rp**6)
        + s6 * (-91*rc**6 - 819*rc**5*rp + 2145*rc**4*rp**2 + 1125*rc**3*rp**3
                - 5035*rc**2*rp**4 + 1881*rc*rp**5 + 969*rp**6))

    E = k * (
        2 * p6 * (-112*rc**6 - 63*rc**5*rp + 1305*rc**4*rp**2 - 1625*rc**3*rp**3
                  - 585*rc**2*rp**4 + 1287*rc*rp**5 + 143*rp**6)
        + s6 * (1456*rc**6 + 1404*rc**5*rp - 14580*rc**4*rp**2
                + 13015*rc**3*rp**3 + 7695*rc**2*rp**4
                - 8721*rc*rp**5 - 969*rp**6))

    F = 12 * k * (
        -p6 * (-28*rc**5 + 63*rc**4*rp + 65*rc**3*rp**2
               - 247*rc**2*rp**3 + 117*rc*rp**4 + 65*rp**5)
        + s6 * (-182*rc**5 + 312*rc**4*rp + 475*rc**3*rp**2
                - 1140*rc**2*rp**3 + 342*rc*rp**4 + 228*rp**5))

    G = k * (
        p6 * (-224*rc**4 + 819*rc**3*rp - 741*rc**2*rp**2
              - 429*rc*rp**3 + 715*rp**4)
        + 2 * s6 * (728*rc**4 - 2223*rc**3*rp + 1425*rc**2*rp**2
                    + 1292*rc*rp**3 - 1292*rp**4))

    H = 4 * k * (
        p6 * (14*rc**3 - 63*rc**2*rp + 99*rc*rp**2 - 55*rp**3)
        + s6 * (-91*rc**3 + 351*rc**2*rp - 459*rc*rp**2 + 204*rp**3))

    return A, B, C, D, E, F, G, H

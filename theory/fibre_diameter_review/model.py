"""Single-fibre quality factor models used in the fibre-diameter review.

Base model mirrors simulation/src/physics.rs (Lee & Liu 1982 Eq. 38 + Davies x 0.67); Rust is not
installed on the laptop, so check() compares against values that code printed earlier.
Variants add what the base model leaves out, to see whether the diameter result survives.
SI units in, QF in kPa^-1 (ln-based)."""
import math

KB, T, MU, MFP, RHO, G = 1.380649e-23, 293.15, 1.81e-5, 66.5e-9, 1000.0, 9.80665


def cc(dp): return 1 + (MFP / dp) * (2.514 + 0.8 * math.exp(-0.55 * dp / MFP))
def diff(dp): return cc(dp) * KB * T / (3 * math.pi * MU * dp)
def ku(a): return -0.5 * math.log(a) - 0.75 + a - a * a / 4


def davies(a, df, u, scale=0.67):
    """Pa per metre of thickness."""
    return scale * MU * u / df**2 * 64 * a**1.5 * (1 + 56 * a**3)


def slip_dp_ratio(a, df):
    """Kuwabara-Pich slip-flow drag / no-slip drag; Kn on fibre radius."""
    kn = 2 * MFP / df
    return ku(a) * (1 + 1.996 * kn) / (ku(a) + 1.996 * kn * (-0.5 * math.log(a) - 0.25 + a * a / 4))


def eta(a, df, dp, u, form="eq38", slip=False, cross=False, impaction=False, gravity=False):
    k, pe, r = ku(a), u * df / diff(dp), dp / df
    cd, ci = {"eq38": (1.6, 0.6), "eq33": (2.6, 1.0)}[form]
    kn = 2 * MFP / df
    e_d = cd * ((1 - a) / k) ** (1 / 3) * pe ** (-2 / 3)
    e_r = ci * (1 - a) / k * r * r / (1 + r)
    if slip:                                    # Liu & Rubow 1990
        e_d *= 1 + 0.388 * kn * ((1 - a) * pe / k) ** (1 / 3)
        e_r *= 1 + 1.996 * kn / r
    out = {"D": e_d, "R": e_r}
    if cross:                                   # Stechkina & Fuchs
        out["DR"] = 1.24 * k**-0.5 * r ** (2 / 3) * pe**-0.5 * (cd / 2.6)
    if impaction:                               # Landahl & Herrmann (no Ku dependence)
        st = RHO * dp * dp * cc(dp) / (18 * MU) * u / df
        out["I"] = st**3 / (st**3 + 0.77 * st**2 + 0.22)
    if gravity:                                 # upper bound: settling along the flow
        out["G"] = RHO * dp * dp * G * cc(dp) / (18 * MU) / u * (1 + r)
    return out


def ln_pf_per_m(a, df, e): return 4 * a * e / (math.pi * df * (1 - a))


def qf(a, df, dp, u, slip=False, scale=0.67, **kw):
    d = davies(a, df, u, scale) * (slip_dp_ratio(a, df) if slip else 1)
    return ln_pf_per_m(a, df, sum(eta(a, df, dp, u, slip=slip, **kw).values())) / d * 1000


def qf_mpps(a, df, u, **kw):
    """(QF at the medium's own most-penetrating size, that size in m)."""
    dps = [10 ** (-8 + 3 * i / 1500) for i in range(1501)]
    return min((qf(a, df, dp, u, **kw), dp) for dp in dps)


def davies_df(a, k_si, scale=0.67):
    """Fibre diameter (m) that reproduces k_si = dp/(L*U) in Pa.s/m^2."""
    return math.sqrt(scale * MU * 64 * a**1.5 * (1 + 56 * a**3) / k_si)


def check():
    # physics.rs `qf` mode, quoted in PAPR Filtration Google Doc.md: 20 um, alpha 0.1
    for u, dp, want in ((.01, .3e-6, 158), (.01, .5e-6, 106), (.053, .3e-6, 10.1), (.053, .5e-6, 7.5)):
        got = qf(.1, 20e-6, dp, u)
        assert abs(got / want - 1) < 0.01, (u, dp, got, want)


if __name__ == "__main__":
    check()
    print("mirror of physics.rs OK")
    DF = (0.3, 0.5, 1, 2, 3, 5, 10, 20, 30)
    for u in (.01, .053):
        for a in (.05,):
            print(f"\nface velocity {u*100:g} cm/s, solidity {a}")
            print("d_f um        " + "".join(f"{d:>8g}" for d in DF))
            q = [qf_mpps(a, d*1e-6, u) for d in DF]
            print("QF at own MPPS" + "".join(f"{x[0]:8.1f}" for x in q))
            print("  that MPPS um" + "".join(f"{x[1]*1e6:8.2f}" for x in q))
            for dp in (.3, .5, 1.):
                print(f"QF at {dp:g} um    "[:14] + "".join(f"{qf(a, d*1e-6, dp*1e-6, u):8.1f}" for d in DF))
            print("-- with slip, cross term, impaction (L&H)")
            kw = dict(slip=True, cross=True, impaction=True)
            for dp in (.3, .5, 1.):
                print(f"QF at {dp:g} um    "[:14] + "".join(f"{qf(a, d*1e-6, dp*1e-6, u, **kw):8.1f}" for d in DF))
            print("-- slip only")
            for dp in (.3, .5, 1.):
                print(f"QF at {dp:g} um    "[:14] + "".join(f"{qf(a, d*1e-6, dp*1e-6, u, slip=True):8.1f}" for d in DF))
    print("\nsolidity effect: QF at own MPPS, 10 um fibre, 1 cm/s; and at 0.3 / 1 um")
    for a in (.004, .01, .02, .05, .1, .15, .2, .3):
        print(f"  {a:5g}  {qf_mpps(a, 10e-6, .01)[0]:7.0f} {qf(a, 10e-6, .3e-6, .01):7.0f} {qf(a, 10e-6, 1e-6, .01):7.0f}")

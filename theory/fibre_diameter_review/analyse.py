"""Pool the four literature CSVs and test for a fibre-diameter effect on QF at fixed particle size.
Every QF is divided by the model's QF for a 10 um fibre at the SAME solidity, velocity and particle size,
so what is left is the diameter dependence (plus noise). Media, not rows, are the unit.
Prints within-source slopes d ln QF / d ln d_f, next to the slope the model predicts at the same points."""
import math, sys
import numpy as np, pandas as pd
from model import qf
D = "data/"

def load():
    c, g, p, n = (pd.read_csv(D + f + ".csv").assign(pool=f) for f in ("classic", "glass", "polymer", "nano_textile"))
    c = c[c.source_key != "Wong1953"]                       # same table, glass.csv has more runs
    g = g[g.source_key != "Blasewitz1951"]                  # classic.csv has plotted points, glass.csv fitted lines
    p = p[p.source_key != "Japuntich1991"]                  # glass.csv keeps the other papers from that rig
    n = n[~n.source_key.isin(set(p.source_key))]            # eight sources read twice
    a = pd.concat([c, g, p, n], ignore_index=True)
    a["QF"] = -1000 * np.log(a.penetration) / a.dP_Pa
    a["sol_known"] = a.solidity.notna()
    a["sol"] = a.solidity.fillna(0.06).clip(upper=0.45)
    a.loc[a.source_key == "Lee1982", "media_charge"] = "none"   # neutralised aerosol, Dacron; matches mechanical theory
    m = a.medium_id.astype(str)
    # Japuntich's 15.5 um polyester: thesis does not state the charge. Bonded in 140 C air, d_f from dP equals the microscope d_f.
    # Any charge left would raise the coarse fibre's QF, i.e. hide an advantage for fine fibres, so including it is the conservative choice.
    a.loc[m.str.startswith("Melty_pore"), "media_charge"] = "none"
    bad = a.source_key.isin(["Dyment1963", "Mori2023", "First1953", "Kornberg1974", "Rossano1955", "Romay1998",
                             "Kulkarni2011", "Sambaer2011", "Orlando2021", "Bergman1980"])
    bad |= (a.source_key == "Blasewitz1951") & (a.df_um > 50)
    bad |= m.str.contains("ST3AL3|Whatman|Sartorius", case=False)
    bad |= (a.source_key == "Trottier1996") & (a.df_um > 10)    # X-rayed felt, may keep charge
    bad |= a.notes.astype(str).str.contains("woven|knit", case=False) & ~a.notes.astype(str).str.contains("nonwoven", case=False)
    a["bad"] = bad
    return a

def base(r, **k): return qf(r.sol, 10e-6, r.dp_um * 1e-6, r.velocity_cm_s / 100, **k)
def full(r, **k): return qf(r.sol, r.df_um * 1e-6, r.dp_um * 1e-6, r.velocity_cm_s / 100, **k)

WIN = {"0.3 um (0.25-0.40)": (.25, .40), "0.5 um (0.45-0.70)": (.45, .70), "1 um (0.8-1.3)": (.8, 1.3), "2 um (1.5-2.9)": (1.5, 2.9)}

def media(a, lo, hi):
    w = a[(a.dp_um >= lo) & (a.dp_um <= hi) & (a.velocity_cm_s <= 35) & (a.QF > 0)].copy()
    w["b"] = w.apply(base, axis=1)
    # pool rows of one medium as total ln(1/P) over total expected, so near-zero-capture rows do not dominate
    w["num"], w["den"] = -np.log(w.penetration), w.b * w.dP_Pa / 1000
    w["m0"] = w.apply(full, axis=1) * w.dP_Pa / 1000
    w["m1"] = w.apply(lambda r: full(r, slip=True), axis=1) * w.dP_Pa / 1000
    k = w.groupby(["source_key", "medium_id"]).agg(df=("df_um", "first"), dft=("df_type", "first"), sol=("sol", "first"), num=("num", "sum"),
        den=("den", "sum"), m0=("m0", "sum"), m1=("m1", "sum"), n=("num", "size"), v=("velocity_cm_s", "median"), q=("QF", "median")).reset_index()
    k["r"], k["p0"], k["p1"] = np.log(k.num / k.den), np.log(k.m0 / k.den), np.log(k.m1 / k.den)
    return k[np.isfinite(k.r)]

def sums(k, col, within):
    """per-source weighted sums; each source's total weight is capped at 12 media"""
    out = []
    for _, f in k.groupby("source_key"):
        x, y = np.log(f.df.to_numpy()), f[col].to_numpy(); w = min(1, 12 / len(f))
        if within: x = x - x.mean(); y = y - y.mean()
        out.append([w * len(x), w * x.sum(), w * y.sum(), w * (x * x).sum(), w * (x * y).sum()])
    return np.array(out)

def solve(S, within):
    n, x, y, xx, xy = np.moveaxis(S, -1, 0)
    return xy / xx if within else (xy - x * y / n) / (xx - x * x / n)

def slope(k, col, within=True): return float(solve(sums(k, col, within).sum(0), within))

def boot(k, col, within=True, B=4000, seed=0):
    """95% interval, resampling whole sources"""
    S = sums(k, col, within); i = np.random.default_rng(seed).integers(0, len(S), (B, len(S)))
    with np.errstate(all="ignore"): return np.nanpercentile(solve(S[i].sum(1), within), [2.5, 97.5])

if __name__ == "__main__":
    a = load(); ok = a[~a.bad]
    sets = {"uncharged or discharged, d_f independent of dp": ok[ok.media_charge.isin(["none", "discharged"]) & (ok.df_type != "davies_effective")],
            "same, plus back-calculated d_f": ok[ok.media_charge.isin(["none", "discharged"])],
            "everything not excluded, incl. unknown charge": ok}
    print("rows", len(a), "after de-duplication;", len(ok), "after exclusions; sources", a.source_key.nunique(), ok.source_key.nunique())
    for name, d in sets.items():
        print(f"\n### {name}: {len(d)} rows, {d.groupby(['source_key','medium_id']).ngroups} media, {d.source_key.nunique()} sources")
        for w, (lo, hi) in WIN.items():
            k = media(d, lo, hi)
            for lab, f in (("d_f 1-35", k[(k.df >= 1) & (k.df <= 35)]), ("d_f <1.5", k[k.df < 1.5])):
                multi = f.groupby("source_key").df.transform(lambda s: s.max() / s.min()) > 1.3
                g = f[multi]
                if g.source_key.nunique() < 2: print(f"{w:20s} {lab:9s} fewer than 2 sources span a 1.3x diameter range"); continue
                lo_, hi_ = boot(g, "r"); la, ha = boot(f, "r", False)
                print(f"{w:20s} {lab:9s} within-source slope {slope(g,'r'):+.2f} [{lo_:+.2f},{hi_:+.2f}] ({len(g)} media, {g.source_key.nunique()} src) model {slope(g,'p0'):+.2f}, with slip {slope(g,'p1'):+.2f}"
                      f" | all-media slope {slope(f,'r',False):+.2f} [{la:+.2f},{ha:+.2f}] ({len(f)} media, {f.source_key.nunique()} src) model {slope(f,'p0',False):+.2f}")
    print("\nPer-source, 1 um and 2 um windows, uncharged set incl. back-calculated d_f")
    for w in ("1 um (0.8-1.3)", "2 um (1.5-2.9)"):
        k = media(sets["same, plus back-calculated d_f"], *WIN[w]); print(w)
        for s, f in k.groupby("source_key"):
            print(f"  {s:16s} " + "; ".join(f"{r.df:g}um a={r.sol:.3f} v={r.v:g} QF {r.q:.1f} x{math.exp(r.r):.2f}(model x{math.exp(r.p0):.2f})" for r in f.sort_values("df").itertuples())[:900])

"""How much do the slopes in analyse.py depend on exclusions, single sources, velocity band and impaction?"""
import numpy as np, pandas as pd
from analyse import load, media, slope, boot, WIN
from model import qf
a = load(); un = a.media_charge.isin(["none", "discharged"])
def run(d, w, lab):
    k = media(d, *WIN[w]); k = k[(k.df >= 1) & (k.df <= 35)]
    g = k[k.groupby("source_key").df.transform(lambda s: s.max() / s.min()) > 1.3]
    lo, hi = boot(g, "r"); print(f"  {lab:44s} {slope(g,'r'):+.2f} [{lo:+.2f},{hi:+.2f}] model {slope(g,'p0'):+.2f}  ({len(g)} media, {g.source_key.nunique()} src)"); return g
for w in WIN:
    print(w); d = a[un & ~a.bad]
    g = run(d, w, "main set")
    run(a[un], w, "nothing excluded"); run(d[d.source_key != "Frising2004"], w, "without Frising2004 (labels look swapped)")
    run(d[d.velocity_cm_s <= 12], w, "face velocity <= 12 cm/s")
    run(d[d.sol_known], w, "solidity reported, not assumed")
    for s in g.source_key.unique():
        f = g[g.source_key == s]; print(f"      {s:16s} {f.df.min():5.2f}-{f.df.max():5.1f} um  n={len(f):3d}  slope {slope(f,'r'):+.2f}  model {slope(f,'p0'):+.2f}")
print("impaction: model slope 4->20 um, a=0.05, 10 cm/s")
for dp in (.3, .5, 1, 2):
    s = [np.log(qf(.05, 20e-6, dp*1e-6, .1, impaction=i) / qf(.05, 4e-6, dp*1e-6, .1, impaction=i)) / np.log(5) for i in (False, True)]
    print(dp, *(f"{x:+.2f}" for x in s))

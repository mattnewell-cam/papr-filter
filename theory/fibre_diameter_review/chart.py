"""fibre_diameter_qf.png: measured QF against fibre diameter at 0.3 and 1 um, both divided by the model's 10 um fibre at the same solidity and velocity."""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
from analyse import load, media, slope, WIN
from model import qf
BLUE, ORANGE, INK, INK2, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "Segoe UI", "font.size": 11, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})
a = load(); d = a[a.media_charge.isin(["none", "discharged"]) & ~a.bad]
fig, ax = plt.subplots(1, 2, figsize=(10, 5), sharey=True, dpi=160)
x = np.geomspace(1, 35, 80)
for p, w, t, dp in ((ax[0], "0.3 um (0.25-0.40)", "0.3 µm particles", .3), (ax[1], "1 um (0.8-1.3)", "1 µm particles", 1.)):
    k = media(d, *WIN[w]); k = k[(k.df >= 1) & (k.df <= 35)]; r = np.exp(k.r)
    p.scatter(k.df, r, s=34, color=BLUE, alpha=.55, edgecolor="white", linewidth=.6, label="Measured, one dot per filter material", zorder=2)
    g = k[k.groupby("source_key").df.transform(lambda s: s.max() / s.min()) > 1.3]
    b = slope(g, "r"); c = np.median(k.r - b * np.log(k.df)); xs = np.geomspace(k.df.min(), k.df.max(), 50)
    p.plot(xs, np.exp(c + b * np.log(xs)), color=BLUE, lw=2.2, label="Trend in the measurements", zorder=3)
    y = [qf(.05, u * 1e-6, dp * 1e-6, .08) / qf(.05, 10e-6, dp * 1e-6, .08) for u in x]
    p.plot(x, y, color=ORANGE, lw=2.2, label="Theory", zorder=4)
    p.set(xscale="log", yscale="log", xlim=(.9, 38), ylim=(.18, 14)); p.set_title(t, loc="left", fontsize=13, fontweight="semibold", color=INK)
    p.xaxis.set_major_locator(FixedLocator([1, 2, 5, 10, 20])); p.yaxis.set_major_locator(FixedLocator([.2, .5, 1, 2, 5, 10]))
    for q in (p.xaxis, p.yaxis): q.set_minor_locator(NullLocator()); q.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    p.grid(color=GRID, lw=.8); p.set_axisbelow(True); p.tick_params(length=0); p.set_xlabel("Fibre diameter (µm)")
    for s in p.spines.values(): s.set_visible(False)
    print(w, len(k), k.source_key.nunique(), "off-axis:", int(((r < .18) | (r > 14)).sum()), "slope", round(b, 2), "5 vs 20 um: x%.2f" % (4 ** -b))
ax[0].set_ylabel("Quality factor relative to theory's 10 µm fibre\n(same solidity and air speed)")
h, l = ax[0].get_legend_handles_labels(); fig.legend(h, l, loc="upper left", bbox_to_anchor=(.065, .99), ncol=3, frameon=False)
fig.tight_layout(rect=(0, 0, 1, .93)); fig.savefig("fibre_diameter_qf.png")

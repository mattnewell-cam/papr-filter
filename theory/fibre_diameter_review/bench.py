"""Does the single-fibre model, given each material's own fibre diameter and solidity, account for
our bench quality factors? Rows are from the DIY PAPR Testing sheet (Roll Tests, Tube filter) and the
Cleanroom testing sheet (fibreglass), read 21 Dec 2026. dp = pressure (Pa); up/down = counts."""
import math
import numpy as np
from model import qf, davies_df, check
check()

# name: (basis weight g/m2 or None, thickness cm per layer, fibre density, k Pa/(cm/s)/cm, [(v cm/s, dp Pa, (up.3,up.5,up1), (dn.3,dn.5,dn1))...])
RHO = {"PET": 1380, "cotton": 1520, "wool": 1310, "glass": 2500}
def r(v, dp, *c): return v, dp, c[:3], c[3:]
kf = 50 / (201.64 / 30.8 * 1000 / (11 * 44 * 2.54**2)) / 2
def fg(dp, up, dn): return r(dp / 2 / kf, dp, *up, *dn)
M = {
 "grey fuzzy": (258, .28301, "PET", 20.435, [r(5.06,322.3,190456,61939,4186,8600,1551,11), r(3.37,196.2,210024,65973,4742,7517,1365,18),
    r(1.63,103.7,220863,70890,4959,3693,883,12), r(.84,64.5,241730,78992,5855,1855,501,0), r(.44,33.4,269182,88270,6276,561,116,0)]),
 "pink": (280, .4688, "PET", 14.932, [r(5.15,322.3,66383,23526,2727,10985,2391,71), r(2.79,173.8,70779,25744,3000,9907,2538,26),
    r(1.63,80.4,97564,30724,3001,11918,3685,52), r(.82,38.4,83784,27837,2579,7467,2186,44), r(.27,20.3,76352,26338,2870,4230,1234,37)]),
 "grey holey": (249, .20149, "PET", 4.428, [r(1.19,13.0,5001,2496,733,1601,678,113), r(2.39,24.5,5001,2496,733,1794,693,72),
    r(3.58,37.5,5001,2496,733,1901,759,54), r(4.78,48.9,5001,2496,733,2017,832,122)]),
 "towel": (None, .26995, "cotton", 13.297, [r(13.5,306.,7689,3519,690,2383,798,29), r(9.64,210.4,7689,3519,690,2561,833,26), r(6.75,140.2,7689,3519,690,2880,949,90),
    r(3.94,89.2,7689,3519,690,2981,1071,90), r(1.97,55.2,7689,3519,690,2745,922,87), r(1.05,34.,7972,4039,785,2372,852,52)]),
 "blue holey": (394, .2903, "cotton", 9.808, [r(10.79,331.5,28652,8986,1081,8568,2215,54), r(7.64,225.2,30173,9737,1110,9040,2218,62), r(5.39,142.4,30890,10380,1656,9336,2357,124),
    r(3.82,91.4,29434,9450,1509,8304,2229,98), r(1.99,43.6,31024,10141,1162,7754,1975,106), r(.90,22.3,24772,8108,1063,4967,1482,108)]),
 "duvet": (655, 1.95159, "PET", 1.58, [r(4.94,114.7,5558,2775,645,1017,414,11), r(3.77,72.2,5624,2730,674,1251,479,44), r(2.82,53.1,5058,2555,645,1216,525,37),
    r(1.98,36.1,4347,2172,516,958,373,63), r(1.2,21.9,3662,1618,384,597,350,36), r(.68,10.6,3832,1749,455,436,261,56)]),
 "wool blanket": (None, None, "wool", 6.556, [r(.99,26.7,7631,3352,508,1591,629,29), r(1.7,43.,7631,3352,508,1913,770,68), r(3.57,86.3,7631,3352,508,2407,757,73),
    r(4.81,123.8,7631,3352,508,2532,758,37), r(6.81,180.,7631,3352,508,2389,626,26), r(9.08,233.4,7631,3352,508,2602,833,43)]),
 "pillow filling*": ("a", .0142, "PET", .192, [r(1.66,19.1,10618,5041,1481,434,198,12), r(3.4,39.6,10618,5041,1481,1144,603,72), r(6.6,75.8,10618,5041,1481,1802,844,69),
    r(13.7,158.4,10618,5041,1481,2516,874,134), r(25.6,294.7,10618,5041,1481,2048,647,20)]),
 "fibreglass, salt": ("a", .0044, "glass", kf / 15, [fg(p, (289039,184176,43272), d) for p, d in ((8,(1344,692,58)),(13,(2402,1192,75)),(18,(3624,1812,103)),
    (26,(6127,2941,268)),(35,(6721,3311,191)),(51,(9028,4348,402)),(59,(10338,4829,327)))]),
 "fibreglass, WD40": ("a", .0044, "glass", kf / 15, [fg(p, u, d) for p, u, d in ((13,(222339,125639,27200),(2343,957,44)),(19,(213423,120333,25907),(4632,2185,176)),
    (31,(205479,115615,24764),(6213,2529,199)),(43,(190848,106953,22680),(8695,4030,177)),(58,(183561,102652,21654),(10978,4423,274)),
    (70,(170321,94861,19808),(12123,5118,296)),(86,(151713,84009,17035),(10452,4490,386)),(117,(145392,80343,16084),(12506,5130,299)))]),
}
# Amodo BIOHARD Table 1: v, dp, PF >1 um, density kg/m3, thickness cm
AMODO = [(6.4,500,4850,65,8), (6.4,78,51,74,1.5), (6.4,34,4.5,14,8), (5.3,114,96,11,60)]

def solidity(m):
    w, t, f = m[:3]
    if w == "a": return t
    if w is None: return None
    return w / (t * 10) / RHO[f]          # g/m2 / mm = kg/m3

def at(rows, i, v0):
    """measured QF at v0 from a log-log line through the series; None if v0 is >15% outside it"""
    v = np.array([x[0] for x in rows if x[3][i] > 0]); q = np.array([1000*math.log(x[2][i]/x[3][i])/x[1] for x in rows if x[3][i] > 0])
    if v0 < v.min()/1.15 or v0 > v.max()*1.15: return None
    return math.exp(np.polyval(np.polyfit(np.log(v), np.log(q), 1 if len(v) < 5 else 2), math.log(v0)))

rows_out = []
if __name__ == "__main__":
    f = lambda x, n=0: "   -" if x is None else f"{x:{4+(n>0)}.{n}f}"
    for v0 in (1.2, 4.8):
        print(f"\nQF kPa^-1 at {v0} cm/s: measured | model at the material's own d_f and solidity | ratio")
        print(f"{'material':18s} solid  d_f*   0.3um             0.5um             1um")
        for n, m in M.items():
            a = solidity(m); d = davies_df(a, m[3]*1e4) if a else None
            s = f"{n:18s} {f(a and a*100,1)}% {f(d and d*1e6,1)} "
            for i, dp in enumerate((.3, .5, 1.)):
                q = at(m[4], i, v0); p = qf(a, d, dp*1e-6, v0/100) if a else None
                s += f" {f(q)} |{f(p)} |{f(q/p if q and p else None,1)}"
            print(s)
    print("\nAmodo fibreglass, >1 um counts")
    for v, dp, pf, rho, t in AMODO:
        a = rho / 2500; d = davies_df(a, dp / (v/100) / (t/100)); q = 1000*math.log(pf)/dp; p = qf(a, d, 1e-6, v/100)
        print(f"  {rho} kg/m3 x {t} cm: solidity {a*100:.1f}%, d_f* {d*1e6:.1f} um, QF {q:.0f} | model 1.0 um {p:.0f} | ratio {q/p:.2f}")
    a = 30.3/.235/910; e = .282; dP = 2.75*9.80665
    for d in (5.6,):
        print(f"\nToyobo discharged meltblown, 5 cm/s, 0.3-0.5 um: solidity {a:.3f}, QF {-1000*math.log(1-e)/dP:.1f} | model {qf(a,d*1e-6,.3e-6,.05):.1f} at 0.3, {qf(a,d*1e-6,.4e-6,.05):.1f} at 0.4 um")

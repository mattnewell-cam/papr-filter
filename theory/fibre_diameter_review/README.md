# Does fibre diameter affect quality factor? (review, 21 Dec 2026)

QF in kPa⁻¹ throughout. For agents; the short version is §8 of `../THEORY.md`.

**Answer.** "Fibre diameter cancels" is true only when each medium is judged at its own MPPS. At a fixed particle size:

| particle | measured effect, d_f 1–35 µm, uncharged media | theory (Eq. 38 + Davies × 0.67) |
|---|---|---|
| 0.3 µm | none: QF ∝ d_f^−0.02, 95% interval −0.34 to +0.16 (186 media, 20 sources) | d_f^+0.05 |
| 0.45–0.7 µm | finer better: −0.52 (−0.75 to −0.02; 102 media, 8 sources) | −0.48 |
| 0.8–1.3 µm | finer better: −0.72 (−1.20 to −0.07; 37 media, 5 sources). 5 µm vs 20 µm = ×2.7 | −0.69 |
| 1.5–2.9 µm | unclear: −0.34 (−0.68 to +0.78; 30 media, 4 sources) | −0.67 |
| 0.3 µm, d_f < 1.5 µm only | finer better: −0.39 (−0.63 to −0.05; 65 media, 10 sources) | −0.30, −0.46 with fibre slip |

![chart](fibre_diameter_qf.png)

## Method

- `data/*.csv`: 2,743 readings from four literature searches (classic, glass, polymer, nano/textile); `data/*_notes.md` give
  source links, how each number was read, doubts, and papers that could not be obtained. `data/BRIEF.md` is the schema.
- `analyse.py` removes duplicates and suspect rows, divides each medium's QF by the model's QF for a 10 µm fibre at the same
  solidity, velocity and particle size, then fits ln(QF ratio) on ln(d_f) **within each source** (sources spanning < 1.3× in
  d_f dropped, each source capped at the weight of 12 media). Intervals resample whole sources. Missing solidity is set to 0.06.
- `sensitivity.py`: the 0.3 µm slope stays between −0.03 and +0.03 under every exclusion choice tried. The 1 µm slope is −0.58 to −0.84.
- `chart.py` draws the figure. `model.py` mirrors `simulation/src/physics.rs` (matches its printed QFs within 1%).
- Run: `uv run --no-project --with numpy --with pandas python analyse.py`.

## What the 1 µm result rests on

Five sources. The three with a wide diameter range agree in sign: Scurrah 1999 steel webs, 1.5–12 µm, slope −0.46; Japuntich 1991
glass papers vs 15.5 µm polyester, −1.19; Wong 1953 glass mats, 3.5–9.6 µm, −1.38. Two disagree: Hiller 2025 (2.4–4.6 µm, +0.48,
solidity varies 0.06–0.25) and Frising 2004 (2 media, SEM labels look swapped). Tables checked against page images: Scurrah
3.8, 3.9, A2.2, A2.3; Japuntich 5.1; one page of Wong's Table 6. Everything else is as transcribed by the search agents.
Japuntich does not state the polyester's charge; any charge would raise the coarse fibre's QF and hide the effect.
Excluding low velocities matters: at ≤ 12 cm/s only, the 1 µm interval widens to −1.07 to +0.94. No source that varies
diameter covers 1 µm below 5 cm/s; theory at 1.2 cm/s gives 5 µm fibre ×1.5 over 20 µm there, against ×2.1 at 5 cm/s.

## Theory

- Re-derived by hand: Λ_MPPS = 0.911·αL((1−α)Ku)^−½·d_f^−2·U^−½(C_c kT/η)^½, so QF_MPPS ∝ d_f^0 stands.
- The MPPS itself moves as d_f^½·U^−¼. At fixed d_p, QF against d_f is U-shaped (diffusion ∝ d_f^+⅓, interception ∝ 1/d_f),
  with the minimum at the d_f whose MPPS equals d_p: 1.8 µm for 0.3 µm particles at 1 cm/s, 5.6 µm at 10 cm/s, 23 µm for 1 µm at 1 cm/s.
- Adding fibre slip, the cross term or impaction does not change that shape.

## Bench materials (`bench.py`, each at its own Davies d_f and solidity; measured | model)

| 4.8 cm/s | solidity | d_f (µm) | QF at 0.3 µm | QF at 1 µm |
|---|---|---|---|---|
| fibreglass | 0.44% | 5.3 | 22 \| 24 | 34 \| 33 |
| grey fuzzy | 6.6% | 8 | 11 \| 11 | 20 \| 16 |
| pink | 4.3% | 7 | 6 \| 12 | 13 \| 18 |
| grey holey | 9.0% | 22 | 19 \| 13 | 45 \| 10 |
| blue holey | 8.9% | 15 | 10 \| 11 | 22 \| 12 |
| duvet | 2.4% | 14 | 16 \| 16 | 35 \| 14 |
| pillow filling | 1.4% | 26 | 34 \| 24 | 50 \| 13 |

- Discharged meltblown ([US10940415](https://patents.google.com/patent/US10940415B2/en), 5.6 µm, solidity 0.142, 5 cm/s, 0.3–0.5 µm): 12.3 | 8.0. Same range as the fabrics.
- At 0.3 µm fibreglass's advantage is solidity, not diameter. Model QF at own MPPS, 10 µm fibre, 1 cm/s: 209 at α 0.004,
  98 at 0.05, 87 at 0.10. Lee & Liu 1982 (`papers/` in the parent repo) measured the same direction: 40–48 at α 0.009–0.017, 13 at 0.30 (11 µm, 0.3 µm, 3 cm/s).
- At 1.2 cm/s, 0.3 µm the model overpredicts every material by about 2×, fibreglass included.
- **Unresolved at 1 µm:** the room-air fabric tests measure 2.6–4.6× above the model, so the bench does not show the fine-fibre advantage the
  literature does. Incense tests are within 0.7–1.9×. Particles well above 1 µm being
  counted in the 1 µm channel would do this (see "Particle size" in `../../testing/RESULTS.md`), but that is not confirmed.
- Fibreglass solidity assumes a 15 cm layer, and its velocity rests on an estimated 50 Pa bag-fill pressure.

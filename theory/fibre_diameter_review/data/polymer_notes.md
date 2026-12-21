# Notes on polymer.csv

26 sources, 252 media, 428 rows. QF below is in kPa^-1. Slopes are ordinary least squares of ln QF on ln df, +- standard error.

Tags in the `notes` column:
- `CHARGE SUSPECTED` / `RESIDUAL CHARGE`: `media_charge` is `unknown` and the QF is too high for mechanical filtration, or charge was measured.
- `V_ASSUMED`: the paper gives a flow but no area; 100 cm2 (TSI 8130/3160 holder) was assumed.
- `ASSUMED` particle size: the paper names a TSI photometric tester but no size; the usual 0.26 um NaCl mass median was used.
- `DF SERIES`: one lab varied fibre diameter.
- `Davies check`: predicted/measured dP outside 1/3 to 3. For meltblown this is nearly always because the SEM number-mean diameter is much smaller than the diameter that sets dP. The rows are kept as published.

## Sources

**Kerner2021.** [Atmosphere 12:65](https://doi.org/10.3390/atmos12010065), read from the [Kaiserslautern repository PDF](https://kluedo.ub.rptu.de/files/6247/atmosphere-12-00065-v2.pdf); a [FILTECH companion paper](https://exhibitors.filtech.de/media/g08-01_-_kerner_-_technische_universitaet_kaiserslautern_-_germany.pdf) covers the same media. Nine electret media, neutralised NaCl, 0.3 um by SMPS, 2 and 8 cm/s. df is the SEM arithmetic mean of upstream and downstream faces; solidity by helium pycnometry; dP scaled from air permeability at 200 Pa. The 24 h saturated IPA vapour state is recorded. The authors show liquid IPA leaves charge on media 2, 5, 6 and 10. Media 3, 8 and 9 were only given a 5 min liquid dip, so they are `unknown`. Efficiencies of the coarse media are only 0.06-0.19 and printed to 0.01. The nanofibre medium (4) is excluded.

**Hassan2013.** [J. Membr. Sci. 427:336](https://cbe.ncsu.edu/wp-content/uploads/sites/12/2017/02/hassan.pdf). PP meltblown, conventional and islands-in-sea, 0.34-1.5 um, DOP 0.3 um, 5.3 cm/s. Tested as received; IPA discharge changed efficiency little (Fig 7). df is the SEM number mean, digitised from Fig 5; Fig 11b plots A2 and A3 at 0.64 and 0.45 um, which disagrees with Fig 5. Davies with the SEM mean overpredicts dP by about 5x (C) to 30x (A4) at an assumed solidity of 0.1 (not reported), so the dP-equivalent diameters are about 3.2 to 1.85 um, a much narrower range than the SEM means. B3 and B4 dP are about 2.5 Pa. Neutralisation not stated.

**Japuntich1991.** [Loughborough PhD thesis](https://repository.lboro.ac.uk/articles/thesis/Clogging_of_fibrous_filters_with_monodisperse_aerosols/9239723). Five uncharged carded PET webs, all 15.5 um (optical microscope), solidity 0.034-0.10, neutralised aerosol, 10 cm/s; DOP 0.3 um by photometer, monodisperse stearic acid 1.2-4.5 um (aerodynamic). Four Hollingsworth & Vose GLASS papers measured on the same rig are included as comparators; their df is calculated from dP, and they are not polymer.

**Zhang2021.** [Polymers 13:485](https://doi.org/10.3390/polym13040485). PP meltblown + 0.5% Mg stearate before corona charging, TSI 8130, 14.2 cm/s. NaCl series varies basis weight at 1.9 um; oil series varies drawing-air pressure (1.55-2.31 um). The oil-series dP was reported for the charged state of the same webs. Surface potential of the uncharged webs not given.

**Zhang2018.** [RSC Adv., 10.1039/c7ra10916d](https://doi.org/10.1039/c7ra10916d), read as [PMC HTML](https://pmc.ncbi.nlm.nih.gov/articles/PMC9078473/). Same group, uncharged PP meltblown at 1.9-2.0 um: collector distance changes solidity, Mg stearate content changes nothing. Basis weight not found. QF is 11-14, against about 6 in Zhang2021 for webs of the same df and tester; not explained.

**Lee2020.** [Polymers 12:721](https://doi.org/10.3390/polym12030721). Two PP meltblowns and two electrospun webs, ethanol 5 min (>90% of potential removed), neutralised NaCl, 12.5 cm/s. P and dP digitised from Fig 4a,b. The QF axis of Fig 4c is 10x too high against those values. The paper gives CMD 0.075 um; the 0.26 um in the CSV is the usual mass median.

**US6406657.** [3M patent](https://patents.google.com/patent/US6406657B1/en). PP meltblown "effective fibre diameter about 8-9 um" by Davies (circular). IPA-washed and untreated comparative examples, DOP, 6.9 cm/s. Washed and untreated agree.

**US5496507.** [3M patent](https://patents.google.com/patent/US5496507A/en). Two poly(4-methyl-1-pentene) meltblowns before hydrocharging, Davies df 14 um, 26.7 cm/s. Comparative examples 1-2 were weakly hydrocharged and are excluded.

**US10940415.** [Toyobo patent](https://patents.google.com/patent/US10940415B2/en), Table 2, comparative 2-2. Ethanol-discharged PP meltblown, Davies df 5.64 um, ambient dust 0.3-0.5 um, 5 cm/s. No dP is given for the first invention's samples.

**US8986432.** [Hollingsworth & Vose patent](https://patents.google.com/patent/US8986432B2/en). Nano-meltblown at 0.25, 0.32 and 0.8 um. Charge state not stated; QF 117-162 indicates charge. `unknown`.

**US6858057.** [Hollingsworth & Vose patent](https://patents.google.com/patent/US6858057B2/en) (Table I also in US6554881). Fine PP meltblown (1.0-1.2 um by SEM) on a coarse meltblown and spunbond, soaked in IPA + 1% DOP, 5.33 cm/s. dP is of the whole composite. Particle size not stated. Webs not treated to remove charge are `unknown` and their df is calculated from air permeability. Table VII is garbled in the text and was skipped; Table XII has no df. In Table XI, P is printed as 34.86 but only 84.86 fits the stated range and alpha.

**US4824451.** [Kimberly-Clark patent](https://patents.google.com/patent/US4824451A/en). Twenty PP meltblowns, DOP 0.3 um, 2.5-7.6 cm/s. The patent calls them uncharged but reports no measurement. df "about 5 to 6 um" from SEM photographs; dP implies about 2.5-3 um. `unknown`.

**US10456724.** [DuPont patent](https://patents.google.com/patent/US10456724B2/en), comparative example C5. PP nanofibre + spunbond with measured charge 0 kV. df is the number mean of all fibres; fibres over 3 um are 74% of the mass.

**Romay1998.** Aerosol Sci. Technol. 28:224 (already in `papers/`). Split-film PP electret, 16.1 um calculated from dP, IPA immersion, zero-charge monodisperse NaCl, 10 cm/s; digitised from Fig 2. Only one of the media has a discharged curve. QF at 0.3 um is 19, against 4-6 for Japuntich's 15.5 um PET at the same velocity, so residual charge is possible.

**Liu2019.** [IJERPH 16:247](https://doi.org/10.3390/ijerph16020247). Three PET felts, 16 um, never corona charged, KCl by optical size channel, 1.67 cm/s. QF is about 10x a mechanical estimate; needling charge or charged aerosol suspected. PTFE-membrane felts excluded. `unknown`.

**Xu2021.** [Chem. Eng. J. 423:130175](https://doi.org/10.1016/j.cej.2021.130175), read as [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8523218/). PE meltblown, 34 um, QF 264: not mechanical. `unknown`.

**Zhang2023.** [Toxics 12:3](https://doi.org/10.3390/toxics12010003). Commercial masks washed in 75% IPA, surface potential 0 +- 3 V, 150 nm PSL, 5.1 cm/s. The aerosol was not neutralised and the authors say this overstates efficiency. df is "approximately 3 um" for the meltblown layers, not per mask. dP is of the whole mask before washing.

**Ertogrul2026.** [Tekstil ve Konfeksiyon 36(3)](https://doi.org/10.32710/tekstilvekonfeksiyon.1680999). As-produced PLA and PP meltblown, 2.2-3.7 um (SEM, 160 fibres), neutralised NaCl, 15.8 cm/s. The printed solidities (20-52%) do not follow from the basis weights and thicknesses (2-4%); the CSV holds the recalculated values.

**Dhar2026.** [J. Mater. Sci., 10.1007/s10853-026-13145-5](https://doi.org/10.1007/s10853-026-13145-5), read as [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13328327/). PLA and PLA/PHA meltblown before corona, 3.0-6.3 um. As-produced webs had small potentials of either sign and were not discharged. `V_ASSUMED`; air permeability agrees within about 20%.

**Zhu2023.** [RSC Adv., 10.1039/d2ra08274h](https://doi.org/10.1039/d2ra08274h), read as [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9996230/). PLA meltblown before electret treatment, 5.0-7.4 um, DOP 0.3 um. Charge not measured and QF 36-49. `unknown`, `V_ASSUMED`.

**Halamicek2023.** [PLOS ONE, 10.1371/journal.pone.0291679](https://doi.org/10.1371/journal.pone.0291679) and its S3 data file. Whole FFP2 masks after 24 h saturated IPA vapour, paraffin oil at 0.1, 0.3, 0.6 um, 8 cm/s, not neutralised. dP is derived from the reported E and QF. df is of the filter layer only; dP includes the spunbond.

**Gungor2022.** [ACS Omega, 10.1021/acsomega.2c05449](https://doi.org/10.1021/acsomega.2c05449), read as [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9773963/). Solution-blown PA6 (no electric field), 0.07, 0.23 (bimodal) and 1.76 um, 15.8 cm/s. Charge not measured. The nanofibre rows may also be in the nanofibre pool.

**Larsen2021.** [ACS Appl. Polym. Mater. 3:1022](https://doi.org/10.1021/acsapm.0c01294), read from [OSTI 1787960](https://www.osti.gov/biblio/1787960). Six PP meltblowns that were not corona charged. df is the SEM median read from a violin plot whose axis labels are misprinted (0/3/5/8/10 are 0/2.5/5/7.5/10). `V_ASSUMED`.

**Gobi2019.** [J. Textile Eng. Fashion Technol. 5(2):81](https://doi.org/10.15406/jteft.2019.05.00185). Fifteen carded PET/cotton/viscose blends, all about 11 um from denier and micronaire. dP is derived from air permeability with an assumed 125 Pa test pressure. QF up to about 80 at 0.3 um indicates triboelectric charge. `unknown`.

**Liu2020.** [Materials 13:4774](https://doi.org/10.3390/ma13214774). PP meltblown electret, 2.64 um, aged by heat and humidity; surface potential still -1.01 kV. `unknown`.

**Payen2009.** [PhD thesis, Valenciennes](https://theses.fr/2009VALE0037), [open PDF](https://ged.uphf.fr/nuxeo/site/esupversions/bd8315f7-f645-44ee-81f6-7b7de013ae8f), in French. The widest one-lab diameter series here: round PET staple 10.9-28.2 um (microscope), split segmented fibres 4.9-14.9 um (df back-calculated from dP/efficiency models, so circular), blends and shaped fibres. Paraffin oil 0.6 um at 20 cm/s; fluorescein 0.18 um at 4 cm/s for the PET staple. Neutralisation not stated. PET/PA6 webs did not change after IPA; PP/PE webs were tested discharged.
Unit problem: E and air permeability are printed "corrected" to 1 mm thickness, and the permeability correction runs in opposite directions in different tables. In Table III.3 (PET staple) perm* = raw x thickness, which is correct and matches Davies with the measured diameters. In Tables III.5 and III.7 (split fibres) perm* = raw / thickness: sample D3A2 gives 207 Pa and 35.1% that way, against bench values of 209 Pa and 35.15% in Table V.12, and the thesis's own Davies diameters also need it. This is my inference; the thesis does not mention it. Using the split-fibre tables as printed gives QF from 1.5 to 7.4, with a false rise for thin, fine samples. The blend rows use the Table III.3 convention (Table III.13 repeats its C2 and D2 values unchanged). The shaped-fibre rows assume it without confirmation. Table III.12 misprints the thickness of blends AE(C2) and LE(C2); it was recalculated from basis weight and solidity. QF is unaffected.

## Same-lab comparisons that varied fibre diameter

| Source | df um | dp, velocity | QF | slope |
|---|---|---|---|---|
| Hassan2013, single layers | 0.34-1.48 SEM | 0.3 um, 5.3 cm/s | 34 to 15 | -0.59 +- 0.13 |
| Zhang2021, air pressure | 1.55-2.31 SEM | 0.33 um, 14.2 cm/s | 4.5-5.0 | -0.05 +- 0.18 |
| Larsen2021 | 1.4-2.4 SEM median | 0.26 um, 8.3 cm/s | 6.3-9.8 | -0.20 +- 0.39 |
| Halamicek2023, meltblown masks | 1.9-3.0 SEM | 0.3 um, 8 cm/s | 6.0-7.1 | -0.04 +- 0.24 |
| Halamicek2023, with nanofibre/PTFE | 0.05-3.0 SEM | 0.3 um, 8 cm/s | 6.0-28.7 | -0.35 +- 0.03 |
| Gungor2022 | 0.07-1.76 SEM | 0.26 um, 15.8 cm/s | 19, 27, 8 | 3 points |
| Ertogrul2026 | 2.2-3.7 SEM | 0.3 um, 15.8 cm/s | 9.7-11.6 | +0.05 +- 0.15 |
| Dhar2026 | 3.0-6.3 SEM | 0.26 um, 5.3 cm/s | 11.5-17 | +0.05 +- 0.21 |
| Kerner2021, vapour-discharged | 1.7-32 SEM | 0.3 um, 2 cm/s | 41-156 | +0.30 +- 0.17 |
| Kerner2021, vapour-discharged | 1.7-32 SEM | 0.3 um, 8 cm/s | 4-29 | +0.45 +- 0.19 |
| Payen2009, PET staple | 10.9-28.2 microscope | 0.6 um, 20 cm/s | 1.2-1.9 | -0.31 +- 0.11 |
| Payen2009, PET staple | 10.9-28.2 microscope | 0.18 um, 4 cm/s | 28-69 | +0.29 +- 0.29 |
| Payen2009, split PET/PA6 | 4.9-14.9 circular | 0.6 um, 20 cm/s | 1.2-2.9 | +0.14 +- 0.14 |
| Payen2009, split PP/PE | 6.7-14.2 circular | 0.6 um, 20 cm/s | 1.4-2.9 | -0.78 +- 0.17; -0.16 +- 0.32 without sample A1 (the only one above 9.2 um) |

Solidity was not held fixed in most of these. Kerner's media also differ in polymer, web type and original charging method. Japuntich1991 varied solidity at fixed 15.5 um: QF at 0.3 um rises from 3.9 at solidity 0.10 to 5.7 at 0.034.

## Read and excluded

- No dP: US5244482 (PP meltblown 3.2-18.5 um, 1.0 um latex, 10 cm/s, efficiency only), US10213716, Penconek 2025 (Polymers 17:813; no df either), Lee WJ 2023 (Env. Eng. Res. 28:210523), Pu 2018 (Polymers 10:959).
- No df: US4215682, US9687771, US8728212, Lee S 2026 (Polymers 18:1725), Hossain 2020 (PMC7513826), Ou 2020 (PMC7313496), Charvet 2022 (PMC9749850), Lin 2017 (PMC5638397), Sorci 2022 (PMC9185690).
- Charged media only: US5350620, US9266046, US9180392, Lin 2024 (PMC11056944), Molina 2022, Zhang H 2020 (Polymers 12:2341), Jung 2019/2021, Roh 2019, Xiao 2020 (Autex Res. J.; QF 85-370, group averages).
- No size-resolved penetration: US8206484 (MERV average), US5645057 (bacterial efficiency), US9694306, US8512569, US6183670, Naderi 2025 (gravimetric A2 dust), Wang H 2022 (Sci. Rep.; no virgin values), Dixit 2024.
- Electrospun webs, left to the nanofibre pool: Ewell 2026, PMC10071238, Muadtrap 2025, Xing 2024.

## Sought but not obtained

Bot check or refused:
- Huang 2013, [AAQR 12-07-OA-0179](https://aaqr.org/articles/aaqr-12-07-oa-0179) (varies fibre diameter directly), and Jackiewicz 2015, AAQR. The site's Cloudflare check blocked curl and the built-in browser. My attempt to use an archive.org copy was refused by the permission system, so I stopped there.
- NC State repository theses on meltblown (Hassan, Lavoie, Joghataei, Barilovits).
- core.ac.uk copies: Univ. Minho meltblown thesis (322932977), Roy & Ishtiaque 2019 (298005306), Kalaivani 2016 (229215557).
- HAL search for Payen & Vroman papers; CDC stacks 198418; Choi 2017, [Kanazawa repository](https://kanazawa-u.repo.nii.ac.jp/records/9437).

Paywalled or publisher blocked:
- Yeom & Pourdeyhimi 2011, [10.1007/s10853-011-5531-7](https://doi.org/10.1007/s10853-011-5531-7)
- Payen 2012, [10.1177/0040517512449066](https://doi.org/10.1177/0040517512449066) (the thesis above is its basis); Pradhan, [10.1177/1528083714559566](https://doi.org/10.1177/1528083714559566); [10.1177/15589250261416520](https://doi.org/10.1177/15589250261416520)
- Choi 2015, [10.1080/02786826.2015.1086724](https://doi.org/10.1080/02786826.2015.1086724); Kilic 2015, [10.1080/02786826.2015.1061649](https://doi.org/10.1080/02786826.2015.1061649); Walsh & Stenhouse 1998, [10.1080/02786829808965580](https://doi.org/10.1080/02786829808965580); Yang & Lee 2005, [10.1080/10473289.2005.10464655](https://doi.org/10.1080/10473289.2005.10464655); [10.1080/02786826.2017.1423274](https://doi.org/10.1080/02786826.2017.1423274); [10.1080/02786826.2013.778384](https://doi.org/10.1080/02786826.2013.778384)
- Whyte 2022, [10.1016/j.eti.2022.102710](https://doi.org/10.1016/j.eti.2022.102710); Tang 2018, Build. Environ. (IPA liquid against vapour)
- Yang 2012, [PMC7128136](https://pmc.ncbi.nlm.nih.gov/articles/PMC7128136/): only the abstract is in the full-text service.

Not found or connection failed: Nordtest TR 320, IUTA reports on discharged HVAC media, Wang 2026 ES&T SI, Uppal 2013, Tennessee (TANDEC) theses, Caltech thesis 14279. There is therefore no discharged HVAC media dataset in this pool apart from Kerner2021.

# nano_textile pool: notes

789 rows, 338 media, 35 sources. QF below is ln(1/P)/dP in kPa^-1. "TSI 8130" means the NaCl photometric tester (count median 0.075 um, mass median 0.26 um); those rows are entered at dp = 0.26 um.

**Overlap with `polymer.csv`:** Payen2009, Gobi2019, Zhang2021, Zhang2018, Lee2020, Dhar2026, Gungor2022 and Liu2019 are in both files under the same `source_key`, read independently. The values agree to within reading error. Use one copy only. The two files differ on some charge labels, because I used `unknown` for Payen PET and Gungor2022 media where the authors did not check.

**Davies check:** rows more than 3x out carry `CHECK: Davies/measured dP = x` in `notes`. Davies has no slip term, so part of the excess is expected below ~0.2 um.

**Rows not to use for a diameter fit without thought:**
- Rogak2021 `nW5` (wipe): the 2 um diameter is not that of most of the fibre (Davies is 50-230x the measured dP).
- Long2018 and Choi2017AAQR: diameter back-calculated from dP, so QF against df is partly circular.
- Kulkarni2011, Sambaer2011, Orlando2021: efficiency levels off as thickness or particle size rises, so P is probably set by leaks or holes.
- Suspiciously high QF for uncharged media: Gobi2019, Liu2019, Payen2009 at 0.18 um, Jensen2023, Kalani2024 PLA, Bonfim2021 `PET10_0.55`, Salkovskiy2022 `CBRN`, `PVDF` and `12NF`. Charge was not ruled out in any of these.

## Sources: electrospun, blown and meltblown

**Payen2009** ([HAL thesis](https://theses.hal.science/tel-00474263)). Carded, hydroentangled PET webs (10.9-28.2 um, microscope, n>=100), split pie-wedge webs, blends, discharged meltblown and electrospun layers, on one rig with paraffin oil at 20 cm/s. Tables are normalised to 1 mm, and the PET table uses the opposite permeability convention to the split-fibre tables. I undid both and checked against Table III.10 and the printed Davies diameters. Text on p.146 describes the permeability normalisation the other way round from Table III.3. The split fibres are wedge-shaped, with Davies-effective diameters. The electrospun rows include the spunbond, and their thickness comes from a supplier's model. The meltblown row is the middle of the ranges given, not one sample. The 0.18 um fluorescein rows have implausibly high QF (28-69).

**Heikkila2008** (Tampere Univ. of Technology, Publ. 749). PA66 ~0.1 um on a nonwoven, DEHS, optical counter, 10 cm/s, digitised from Fig 28. Substrate subtracted. One diameter at five basis weights.

**Long2018** ([doi](https://doi.org/10.3390/ma11081313)). Papers of pulp, PET and 0-20% fibrillated lyocell (BET 0.80 um), neutralised KCl, 10 cm/s. No mean diameter is measured, so df is Davies-effective, calculated here.

**Salkovskiy2022** ([doi](https://doi.org/10.1038/s41598-022-24739-9)). Needleless electrospun PAN and PVDF, 92-276 nm SEM means, monodisperse DOP at 2.03 cm/s. Spunbond covers included. Charge not checked.

**Kulkarni2011** ([VCU](https://scholarscompass.vcu.edu/etd/2567)). Electrospun nylon 4,6 with a neutraliser during spinning, room aerosol, 0.3-0.4 um bin, 5 cm/s. Doubling the thickness barely changes P.

**Kalani2024** (Waterloo MASc thesis). PP meltblown 4.4-20 um at 85 L/min; test area not stated, 100 cm2 assumed. Basis weight not given. The three coarser webs contain Rose Bengal dye. The PLA series is plotted per mm.

**Deng2019** ([doi](https://doi.org/10.1007/s42452-019-0209-x)). One discharged electrospun PLA layer (0.77 um) on PET web, web included.

**Matulevicius2016** ([KTU thesis](https://epubl.ktu.edu/object/elaba:15264010/15264010.pdf)). Free-standing electrospun PA, PVAc, PAN and CA mats, 149-535 nm, PSL at 0.1 and 0.3 um, 5.3 cm/s. Some mats beaded. Stacks filter less than expected.

**Pakolpakcil2023** ([doi](https://doi.org/10.3390/nano13233150)). Centrifugally spun PBS at three velocities. The tested mat's diameter is not stated outright; 172 nm is assumed.

**Beckman2023** (Atmosphere 14:573). Stabilised PAN at 216 and 462 nm, PAO, 5.2 cm/s. Table 3 mixes clean and loaded dP; the clean values are used, and they reproduce the paper's figures of merit.

**Ewell2026** ([doi](https://doi.org/10.1007/s44493-026-00021-6)). Electrospun PCL, 59-312 nm, neutralised NaCl by mobility, 9.44 cm/s, no loss after isopropanol. The paper reports QF as a slope over several basis weights. Rows restate that slope at a nominal 100 Pa, so P and dP are not single measurements.

**Choi2017AAQR** ([doi](https://doi.org/10.4209/aaqr.2016.06.0256)). Wet-laid PET, 5-30% of 0.78 um fibre in 11.2 um fibre. df is Davies-effective, calculated here. The paper reports strong inhomogeneity.

**Sambaer2011** (postprint, [UTB repository](http://hdl.handle.net/10563/1002159)). One 293 nm polyurethane mat, DEHS, 5.7 cm/s, experimental points of Fig 12.

**Zhang2021** ([doi](https://doi.org/10.3390/polym13040485)). PP meltblown before corona charging, 14.2 cm/s. Includes four diameters (1.55-2.31 um) at 40 g/m2 with paraffin oil. Davies from the stated porosity gives 7-9x the measured dP.

**Zhang2018** ([doi](https://doi.org/10.1039/c7ra10916d)). PP meltblown before charging, ~1.95 um, solidity varied by collector distance. Basis weight not stated.

**Lee2020** ([doi](https://doi.org/10.3390/polym12030721)). Ethanol-discharged PAN 0.55 um, PVDF 1.01 um, PP 2.49 and 3.44 um, 12.5 cm/s. The QF axis labelled Pa^-1 is in mmH2O^-1.

**Dhar2026** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13328327/)). PLA and PLA/PHA meltblown before charging, 3.0-6.3 um at near-equal weight and thickness, 32 L/min; 100 cm2 assumed.

**Hiller2025** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11818477/)). PEF, PET and PBT meltblown before charging, means 2.4-4.6 um, paraffin oil, 9.3 cm/s. Davies gives 5-14x the measured dP, probably because the thickness gauge compressed the webs. For PEF2-1 at 0.4 um, Table 7 (24.6%) and Fig 10 (~13.5%) disagree.

**Penconek2023** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10671976/)) and **Penconek2024** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11679853/)). Solution-blown PLA, 0.37-2.0 um and 0.45-0.62 um, neutralised dust, optical counter. The 20 cm/s velocity is stated only in the 2024 paper. Base fabric included in 2023.

**Pan2024** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11636192/)). Isopropanol-discharged commercial media, 0.084-16.2 um, monodisperse NaCl, 5.35 cm/s. dP scaled from 10.5 cm/s. Supports included. NF-1 efficiency is close to zero.

**LeungSun2020b** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7175919/)) and **LeungSun2020a** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7194611/)). Uncharged electrospun PVDF, 84-525 nm at equal basis weight, 5.3 cm/s. Support included, because its efficiency is not given.

**Gungor2022** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9773963/)) and **Gungor2023** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10040924/)). Solution-blown PA6 and PVDF, 0.07-1.76 um, TSI 8130A, 15.8 cm/s. The mats have dP 13-220x below Davies, more than slip explains, so the SEM mean probably does not describe them (fibre bundling).

**Bonfim2021** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8073527/)). Electrospun recycled PET, 0.66-3.25 um, 4.8 cm/s, 100-250 nm fraction. Porosity was derived from Ergun. Two mats reported as "100%" are not recorded.

**Orlando2021** ([doi](https://doi.org/10.54337/aau468596978)). Electrospun PVA, 213-430 nm, not neutralised. Efficiency is 97-98% for every mat while dP varies 14x. The thesis's 4.2 um cellulose acetate filters were tested at 0.8 m/s and are out of range.

**Jensen2023** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10078598/)). Thick electrospun polystyrene, 3.1 um, 8 cm/s. Called uncharged, but no discharge test. dP is an average of three samples with 40-80% scatter, and is 3-5x above Davies.

**Jung2019** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6631268/)). PP spunbond 23 um and O2-plasma-treated polystyrene 3.1 um, NaCl and DOP, 11.8 cm/s. The plasma web is entered as `discharged` on the authors' interpretation; that was not tested. Its spunbond covers are subtracted.

## Sources: textiles and coarse nonwovens

**Gobi2019** ([doi](https://doi.org/10.15406/jteft.2019.05.00185)). Fifteen carded, thermally bonded polyester/cotton/viscose blends, ~12 um from fibre fineness, neutralised NaCl, 5 cm/s. Permeability test pressure not stated; 125 Pa assumed, and Davies agrees.

**Naderi2025** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12397395/)). 31 needle-punched PP felts of 1.5 denier (15.3 um) and 3 denier (21.6 um) fibre and mixtures, 3.33 cm/s, A2 dust. Efficiency is one number over 1-10 um; dp = 1.5 um is an estimate. Basis weight and thickness per sample are not given.

**Liu2019** ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6351911/)). Clean polyester baghouse felts, 16 um, 500 g/m2, solidity 0.194, 0.23-2.5 um KCl, 1.67 cm/s. dP agrees with Davies, but QF (45-141) is very high.

**Rogak2021** ([arXiv 2008.06001](https://arxiv.org/abs/2008.06001), [SI](https://doi.org/10.6084/m9.figshare.13322844)). Woven, knit and nonwoven household fabrics at 4.9 cm/s, X-ray neutralised NaCl, optical bins. Diameters from optical images in the SI. dP is only given to 1 Pa. `K4x4` dP looks wrong. N95 rows are the isopropanol-treated mask only.

**Zhao2020** ([OSTI 1646803](https://www.osti.gov/biblio/1646803)). Household fabrics on a TSI 8130A at 32 L/min; 100 cm2 assumed. Diameters are "about 10" or "about 20 um" from SEM. dP is up to 24x below Davies for the woven cloths, as air passes between yarns.

**Cao2023** ([doi](https://doi.org/10.4209/aaqr.220387)). Two cotton masks, a nanofibre mask layer and a layered meltblown composite, monodisperse neutralised NaCl, 10.5 cm/s. df is the middle of an SEM range. Electret masks not recorded.

## Checked, not recorded

- No fibre diameter reported: Drewnick 2021 and SI, Bagheri 2021, Pei 2020, O'Kelly 2020, Hao 2020 and 2021, Ou 2020, Jung 2014, AAQR 200633 and 220044.
- [Zulfi 2019](https://doi.org/10.1039/c9ra04877d), electrospun ABS 0.21-0.53 um: incense smoke, particle size not stated.
- Akron thesis: glass fibre. Choi (slip flow) and Huang 2013: no usable efficiency and dP pair for one medium.

## Sought, not obtained

Named in the brief:
- Podgorski, Balazy & Gradon 2006: [10.1016/j.ces.2006.07.022](https://doi.org/10.1016/j.ces.2006.07.022)
- Yun 2007: [10.1016/j.ces.2007.06.007](https://doi.org/10.1016/j.ces.2007.06.007); Yun 2010
- Hung & Leung 2011: [10.1016/j.seppur.2011.03.008](https://doi.org/10.1016/j.seppur.2011.03.008)
- Leung, Hung & Yuen 2010: [10.1016/j.seppur.2009.10.017](https://doi.org/10.1016/j.seppur.2009.10.017)
- Wang, Kim & Pui 2008: [10.1016/j.jaerosci.2007.12.003](https://doi.org/10.1016/j.jaerosci.2007.12.003), [10.1080/02786820802249133](https://doi.org/10.1080/02786820802249133)
- Bao 2016: [10.1016/j.seppur.2015.12.045](https://doi.org/10.1016/j.seppur.2015.12.045); Choi 2017: [10.1016/j.jaerosci.2017.09.020](https://doi.org/10.1016/j.jaerosci.2017.09.020)
- Zhang Q. 2010, Uppal 2013
- Zangmeister 2020: [10.1021/acsnano.0c05025](https://doi.org/10.1021/acsnano.0c05025) (ACS bot check; [Smithsonian copy](https://hdl.handle.net/10088/106157) returns 403); 2021 hydration follow-up: [10.1021/acsanm.0c03319](https://doi.org/10.1021/acsanm.0c03319)
- Rengasamy 2010: [PMC7314261](https://pmc.ncbi.nlm.nih.gov/articles/PMC7314261/) (free to read, but automated access refused)

Theses: [MIT 174615](https://dspace.mit.edu/handle/1721.1/174615), [VCU 1873](https://scholarscompass.vcu.edu/etd/1873), VCU 4677 (Ng), Clemson (Skomra), URI 1989, Napier, NCSU [1840.16/8347](https://repository.lib.ncsu.edu/handle/1840.16/8347), [1840.20/33426](https://repository.lib.ncsu.edu/handle/1840.20/33426), [1840.16/7928](https://repository.lib.ncsu.edu/handle/1840.16/7928), [1840.16/1433](https://repository.lib.ncsu.edu/handle/1840.16/1433).

Others: Heikkila 2008 [10.1002/pen.21070](https://doi.org/10.1002/pen.21070); Payen 2012 (Text. Res. J. 82:1948, the published form of the thesis); Pradhan [10.1177/1528083714559566](https://doi.org/10.1177/1528083714559566); Ewell 2024 [10.1021/acsaenm.4c00083](https://doi.org/10.1021/acsaenm.4c00083); [10.1021/acsami.0c14958](https://doi.org/10.1021/acsami.0c14958); [10.1080/02786826.2014.985782](https://doi.org/10.1080/02786826.2014.985782); [10.1080/02786826.2018.1433813](https://doi.org/10.1080/02786826.2018.1433813); [10.1080/10962247.2013.858652](https://doi.org/10.1080/10962247.2013.858652); [polyester nonwovens, Thermal Science 2019](http://www.doiserbia.nb.rs/ft.aspx?id=0354-98361904291Z) (timed out); Vicenzi 2024 (micmic ozad138); Lamb 1975 and 1979, Boskovic 2005, Omori 2019, Podgorski 2011, Bian 2018 and 2020, Matulevicius 2016 (J. Aerosol Sci.), Hassan 2013, Yeom 2011, Balazy 2004, Steffens 2007, Das 2014, Ahn 2006, Li 2006.

# glass.csv: source notes

897 rows, 27 sources. QF = ln(1/P)/dP in kPa^-1. Face velocity is given with every QF.

- `df_type = other`: Sauter (surface-weighted) mean of a blend of grades, worked out from the recipe, unless the row note says otherwise.
- `df_type = davies_effective`: back-calculated from dP, so circular. Only the four H&V papers (Japuntich1991, Kim2006) use it.
- Rows starting `NOT GLASS` (steel, polyester, discharged felt) came from the same theses as glass data and are kept as same-lab comparators.
- **Duplicates with other files:** Wong1953 and Blasewitz1951 are also in `classic.csv`; Japuntich1991 is also in `polymer.csv` (independent readings of the same figures agree within about 5%). `polymer.csv` lists the H&V papers at 2.1/3.2/3.7/5.4 um (Davies), this file at 1.9/2.9/3.3/4.9 um (Rubow); both are in the thesis table. De-duplicate before pooling.
- 58 rows (all Wong1953) are above 30 cm/s and 15 rows (Trottier1996, Dyment1963) are below 0.1 um. They are flagged or visible in the columns.

## Same-lab series in which fibre diameter varies

**Scurrah1999.** [Loughborough PhD](https://repository.lboro.ac.uk/articles/thesis/Filtration_of_solid_and_liquid_aerosol_particles/9238907) (`papers/Scurrah_1999_...`). Not glass: Bekaert drawn 316L steel webs, monodisperse, nominal 1.5/2/4/8/12 um, plus 32.4 um Melty polyester (author's SEM). Conducting fibre, so no fibre charge. Same solidity across diameters (0.64% as supplied, 1.9% compressed), 5/10/21 cm/s, polydisperse NaCl by optical counter in 15 bins, with SD. dP is the measured linear slope (Table 3.9) x velocity. A Kr-85 source is described on the aerosol line but not restated for the NaCl tests. The coarse webs collect little: rows where 1-P is under twice the SD are marked LOW CONFIDENCE (most 8-32 um rows below 0.6 um). ST3AL3 and ST10AL3 are sintered two-layer media at 23-42% solidity; the ST3AL3 solidity and thickness contradict its stated basis weight.

**Trottier1996.** [Loughborough PhD](https://repository.lboro.ac.uk/articles/thesis/Enhancement_of_the_collection_efficiency_of_fibrous_filtration_in_the_region_of_maximum_penetration/9238010). Binder-free handsheets of Manville grade 106 (0.65 um) and 112 (4.0 um) and four blends; grade diameters are maker's mass means checked by EM. Solidity 0.037-0.047, neutralised DMA-classified NaCl 0.07-0.4 um, 10 cm/s. Penetration and dP mass-corrected by the author, except 0.4 um (raw penetration). The pure 4.0 um sheet has penetration almost independent of size and dP 1.5x Davies; non-uniformity is possible. The thesis also has an X-ray-discharged "approximately 20 um" textile felt (1-5 layers, 28 cm/s), included as `discharged`; Walsh 1995 (same group) found X-rays only partly discharge such a felt.

**Owen1987.** [Loughborough PhD](https://repository.lboro.ac.uk/articles/thesis/Media_arrangement_and_aerosol_loading_characteristics_of_panel_filters/9238394). Six Evans Adlard glass papers, all 95 g/m2, 4% acrylic binder. df is the number median from the author's SEM count (1.18-2.45 um); distributions are wide, and the smallest bin is 0-0.8 um. Penetration and dP are the maker's typical data: DOP at 5.3 cm/s and NaCl at 2.5 cm/s. NaCl size (mass median 0.45 um, GSD 1.8) is from the thesis's general table. The thesis's own size-resolved curves (Fig 3.13) state no velocity and were not used.

**Japuntich1991.** [Loughborough PhD](https://repository.lboro.ac.uk/articles/thesis/Clogging_of_fibrous_filters_with_monodisperse_aerosols/9239723). Four H&V glass papers (1.9-4.9 um, Davies-type diameter, circular) and five 15.5 um polyester webs (microscope, solidity 0.034-0.10, charge not stated) on one rig. DOP 0.3 um at 5.3 cm/s for the glass but 10 cm/s for the polyester; neutralised monodisperse stearic acid 1-2.9 um aerodynamic at 10 cm/s for both. Glass dP scaled linearly to 10 cm/s. Stearic points digitised (+-5%). Six layers of HF0012 pass far more than one layer's penetration to the sixth power, which the thesis does not resolve.

**Kim2006.** [NIOSH contract report](https://web.archive.org/web/2012/http://www.cdc.gov/niosh/npptl/researchprojects/pdfs/NanoparticleFinalReport041006.pdf). Same four H&V papers; Japuntich's neutralised NaCl data at 0.14 and 0.20 um, 5.3 cm/s, digitised from Fig 10 (+-1.5%). dP and diameters from its Table 1.

**Wong1953.** [OSTI 4420896](https://www.osti.gov/servlets/purl/4420896). Glass mats at 3.51, 6.24 and 9.57 um (optical arithmetic mean), solidity 0.05-0.08, near-monodisperse H2SO4 droplets 0.45-1.2 um (geometric diameter), 18-70 cm/s. dP is printed to 0.1 cm H2O, so low-dP rows carry +-10-30%. dP is 2-3x below Davies. Run B-67's dP is a misprint, not used.

**Blasewitz1951.** OSTI [4421013](https://www.osti.gov/servlets/purl/4421013) and [4423760](https://www.osti.gov/servlets/purl/4423760). Hanford glass-fibre beds, 2.3-203 um, 2.54-25.4 cm/s, radioactive process air (activity median about 0.33 um, GSD 2-2.3), not neutralised. Digitised from the authors' fitted lines (scatter +-15%). The authors call the B, 450 and 800 series not quantitative (iodine vapour), so those rows are weak; the 600 series was left out. dP for No. 55 is about 0.3x Davies.

**PenicotBauge1998.** [INPL thesis](http://docnum.univ-lorraine.fr/public/INPL_T_1998_PENICOT_BAUGE_P.pdf). Five commercial glass papers, SEM count means 0.36-5.4 um, uranine mass median 0.18 um GSD 1.78, 18 cm/s, not neutralised. The Whatman 0.36 um result looks leak- or detection-limited.

**Frising2004.** [INPL thesis](http://docnum.univ-lorraine.fr/public/INPL_T_2004_FRISING_T.pdf). SEM count means 0.36-5.14 um plus 27.9 um Reemay polyester. DEHS (not neutralised) and neutralised latex by optical counter; supplier efficiencies at 0.3 um. Several dP values are recovered from the authors' Davies diameter. Doubts: the SEM means of A320 (3.19) and AX1923 (5.14) look swapped in Table 1.6; Whatman and Sartorius penetrations look leak-limited; AX4450 passes 7-13% on one bench and 0.04-0.15% on others; Reemay +-70%.

**Li2026.** [Nanomaterials 16, 607](https://www.mdpi.com/2079-4991/16/10/607). Glass wool + lyocell sheets, SEM count means 0.32-0.52 um, oil mist (mass median 0.33 um), 5.33 cm/s. A fifth sheet (0.225 um) had penetration too low to read. Fibre mix varies with diameter.

**Choi2004.** [US20040224594A1](https://patents.google.com/patent/US20040224594A1/en). One furnish at five pH values; BET diameter 0.81-1.28 um. Aerosol size and velocity taken from the standard DOP test the patent refers to.

**Sealey2010.** [US20100212272A1](https://patents.google.com/patent/US20100212272A1/en). Three H&V media, BET 2.29/2.71/5.16 um, 0.3 um, 5.3 cm/s.

**Sealey2016.** [US20160166962A1](https://patents.google.com/patent/US20160166962A1/en). Code 90 glass (0.20-0.25 um) layers, 0.12 um particles, 2.5 cm/s. FIG. 4 compares 0.25/0.30/0.35/0.40 um fibre on the same backing, but gives only gamma (20.5/20.0/19.0/19.0), no P or dP, so it is not in the CSV.

**Oshitari1988.** [US4728349A](https://patents.google.com/patent/US4728349A/en). 0.245 um glass on polypropylene and 0.315 um on nylon, 2.5 cm/s, 0.3 um. Midpoints of stated ranges, so QF is only good to about +-50%.

**Hokuetsu patents.** [Meguro2024 JP7508387B2](https://patents.google.com/patent/JP7508387B2/en), [Meguro2021 JP6964033B2](https://patents.google.com/patent/JP6964033B2/en), [Sato2017 US9656196B2](https://patents.google.com/patent/US9656196B2/en), [Sato2017b JP6087207B2](https://patents.google.com/patent/JP6087207B2/en), [Sato2008 JP2008194584A](https://patents.google.com/patent/JP2008194584A/en), [Yamamoto2018 JP6270971B2](https://patents.google.com/patent/JP6270971B2/en), [Tashiro2025 EP4176956B1](https://patents.google.com/patent/EP4176956B1/en), [Soyama2015 US8951324B2](https://patents.google.com/patent/US8951324B2/en). Handsheets from named glass grades at 5.3 cm/s, PAO counted at 0.3-0.4 um (0.10-0.15 um for Tashiro and Soyama), not neutralised. df is the Sauter mean of nominal grades; chopped strand of 6 um pulls the mean about. Within a patent, binder or resin treatment changes QF as much as the furnish. dP of Comp2 and Ex11 in Meguro2021 looks 2-4x low. A decimal point in Yamamoto2018 Comp4 is doubtful.

## Single-diameter sources

**Harrop1969.** [Loughborough PhD](https://repository.lboro.ac.uk/articles/thesis/The_effect_of_fibre_configuration_on_the_efficiency_of_aerosol_filtration/9238325). Monodisperse 17.3 um glass (GSD 1.11) at 3-15% solidity, neutral 2.0 um NaCl, 12 cm/s, single results. dP interpolated from Table 36 (units of inches water confirmed from eq 127). Charged-particle results not used.

**Dyment1963.** [OSTI 4885363](https://www.osti.gov/servlets/purl/4885363). Aerosolve 95, 0.85 um by EM, NaCl 0.04-0.45 um, not neutralised. QF 110-150 at 5 cm/s is 4-5x every other glass paper; particle charge is the likely cause. dP is 0.24x Davies.

**Silverman1952.** [OSTI 4397910](https://www.osti.gov/servlets/purl/4397910). FG25 glass-wool batt, 3-5 um, second-hand DOP figure (93% at 14.2 cm/s).

**Godoy2019.** [Lorraine thesis](https://theses.fr/2019LORR0287/abes). D-309 paper; same product and supplier efficiency as Frising2004, so not independent.

**Mori2023.** [US20230356152A1](https://patents.google.com/patent/US20230356152A1/en). Hokuetsu H750 paper. Stated 0.88 um does not fit its dP (10x below Davies); treat the diameter as doubtful.

## Read and not usable

- [Krinitsin 2022](https://journals.narfu.ru/index.php/fj/article/download/935/593): same-lab 80 g/m2 sheets of 0.25/0.40/0.60 um glass, but no velocity or particle size, and dP about 100x below Davies. Implied QF 106-141 / 270-344 / about 250.
- Walsh 1995 ([Loughborough](https://repository.lboro.ac.uk/articles/thesis/The_behaviour_of_electrically_active_and_prefilter_fibrous_filters_under_solid_aerosol_load/13568174)): 31 um polyester size-resolved penetration, clean dP not readable; "discharged" electret only partly discharged. Stenhouse 1973: wire grids.
- Bortolassi 2019 (efficiency about 100%, not resolvable), Mouret 2008 (3-90 nm only), Bourrous 2014, Joubert 2009, Nuvoli 2021, Alilou 2018 (no clean efficiency + dP pair found), Cabaset 2025 (efficiencies simulated).
- No fibre diameter or no matching dP: ORNL-4524, HW-20332, HW-26489, KAPL-1088, OSTI 4035550, 6546443, 5302299, 6006580, 808763, 4372668, 4350532; Amodo BIOHARD fibreglass report. NYO-1581's glass data are at 110 cm/s (its cotton table is in `classic.csv` as First1951).
- Patents without the needed set: US6277777B1, US6933252B2, US6358871B1, US20100192531A1, US20120031063A1, US12478904B2, JP5688942B2, US5785725A, JPH09155127A, US9211491B2, JP2010094580A, JP2006167491A, CA1190156A, US7582132B2, US6261335B1.

## Sought, not obtained

- [Thomas 2019](https://doi.org/10.1016/j.seppur.2019.01.043), [Charvet 2018](https://doi.org/10.1016/j.seppur.2018.06.045), [Thomas 2025](https://doi.org/10.1016/j.ces.2025.123125): ScienceDirect paywall.
- [Zikova 2015](https://doi.org/10.1080/02786826.2015.1020997), [Hwang 2018](https://doi.org/10.1080/02786826.2017.1423274), [Podgorski 2010](https://doi.org/10.1080/02786826.2010.531300): Taylor & Francis paywall.
- Japuntich 2007 and Kim 2007 journal papers (Springer paywall); the same media are covered by Japuntich1991 and Kim2006.
- hal.univ-lorraine.fr, asnr.hal.science and aaqr.org (Steffens & Coury 2007): bot check, not bypassed. DTIC AD0734825, AD0469975, AD0469977, AD0469702: 403.
- Kang 2018 Minnesota thesis, Tronville 2008/2009, and the theses of Geryes 2009, Gougeon 1994, Payet 1991, Calle 2000: no open copy reached.
- No full text found: Moelter & Fissan 1997, Hinds & Kadrichu 1997, VanOsdell 1990, Dhaniyala & Liu, Lifshutz, Thomas & Lapple 1961, Thomas & Yoder 1956, Callinan & Lucas (NRL 4042), Lockhart (NRL 6054), Werner & Clarenburg 1965.
- JPH10156116A and JP2003071219A (0.65 against 0.50 um blends): Google Patents text lacks the table images.
- No fibre-maker handsheet table by grade code (Johns Manville, Lauscha, Unifrax/Alkegen) with penetration and dP was found.

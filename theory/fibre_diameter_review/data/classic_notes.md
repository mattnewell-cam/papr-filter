# Classic fibre-bed experiments: notes for `classic.csv`

629 rows, 9 sources, 98 media. QF below is in kPa^-1.

**Overlap with `glass.csv`: Blasewitz1951 and Wong1953 are in both files. Use one copy of each.**
- Wong1953: the 23 rows here are identical in value to rows in `glass.csv`, which also holds the 31-69 cm/s runs. Prefer `glass.csv`.
- Blasewitz1951: read independently. This file has 238 rows from the plotted points; `glass.csv` has 114 from the authors' fitted lines. Where velocities match, dP mostly agrees within 10% (worst 23%) and QF mostly within 15%. The AA diameter differs: 1.28 um here (nominal), 2.31 um there (21 fibres).
- Dyment1963 and Silverman1952 were on this pool's lead list but are already in `glass.csv`, so are not repeated here.

`df_type` = `other` means an optical-microscope mean unless the row says different.

## Sources used

**Lee1982** (`papers/Lee_1982_experimental-...pdf`), 309 rows. Polyester mats, 11.0 and 12.9 um, solidity 0.0086-0.42, monodisperse neutralised DOP 0.1-1.3 um, 1-30 cm/s. Single-fibre efficiency digitised from Figs 4-13 (+-4%), converted to penetration with the paper's Eq 3. dP from its measured drag parameter (Table 1). Fibre charge not measured. The two diameters are too close to test a diameter effect; it is a solidity sweep. Points hidden under other symbols were skipped. Table 1's solidity 0.963 is a misprint for 0.0963.

**Blasewitz1951** ([Part 1](https://www.osti.gov/servlets/purl/4421013), [Part 2](https://www.osti.gov/servlets/purl/4423760)), 238 rows. Hanford deep glass beds, 1.28-203 um, 2-24 in deep for most, 0.25-1.5 in for the fine grades. Aerosol is radioactive particles in process-cell air, measured by activity, about 0.3 um but 0.19-0.66 um on different days. Penetration from Appendix C points (+-4% reading; replicates scatter +-15%, more for 115K). dP from Appendix B, on separate beds. Rows are `derived` where dP had to be scaled in velocity, depth or density. Diameters are nominal averages; AA is uncertain (see above). The B, 450, 600 and 800 curves are marked UNRELIABLE because the authors reject them (I-131 vapour).

**Thomas1953** ([Ohio State thesis](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu1486467544554745&disposition=inline)), 31 rows. Glass pads of 1.29, 7.6, 10.8 and 29.5 um, 0.39-30 cm/s, all tabulated (Table 7). Diameter is length-weighted, sum(ND^2)/sum(ND), counted by microscope; count means are 0.49, 7.3, 9.4 and 28.5 um. Aerosol is dye droplets, impactor mean 0.4 um by mass; a later citation of the published version gives 0.29 um, not checked. dP below about 5 cm/s is the author's linear extrapolation. Pads per run about 5; repeatability 6%; pad density +-15-20%. Two table misprints corrected (runs 28, 52; see rows). Runs above 1 ft/s left out.

**Wong1953** ([COO-1012](https://www.osti.gov/servlets/purl/4420896)), 23 rows. Glass mats of 3.51, 6.24 and 9.57 um, solidity 0.046-0.086, H2SO4 droplets 0.45-1.1 um, 18-32 cm/s (Table 6). Only the middle 1.9 cm of a 4.1 cm mat was exposed, so air spreads sideways and the stated velocity is too high by an unknown amount. dP is 0.26-0.49 of Davies for all three fibres. dP was read to 0.1 cm water, which is +-17% on the thinnest-drag runs.

**Kornberg1974** ([13th AEC Air Cleaning Conf.](https://www.osti.gov/servlets/purl/4179572), pp 466-500), 8 rows. Stainless-steel mats of 4, 8 and 12 um at one solidity (0.0057), NaCl counted by electron microscope at 0.126 and 0.178 um, air at 83 C. Bed depth is not given, so penetration and dP are computed for a notional 10 mm; only QF is meaningful. Efficiency digitised from Fig 5 (+-5%). The 4 um point labelled 6 cm/s sits at a Peclet number for about 10 cm/s. Authors report counting errors and trouble with the 12 um filter. Smaller particles and hotter runs were left out.

**First1951** ([NYO-1581](https://www.osti.gov/servlets/purl/4386542)), 11 rows. Cotton beds, 9.4-16.0 um (geometric mean, light microscope), 1 lb/ft3, 5.5 in deep, tobacco smoke 0.25 um by stain, 15.2 cm/s. Natural fibre, charge unknown, several chemical treatments. The follow-up report NYO-1591 says the dP cylinder read low.

**First1953** ([NYO-1586](https://www.osti.gov/servlets/purl/4372668)), 6 rows. 50 um glass and two cottons with 2.0 um methylene blue at 16.8 cm/s. Glass dP is 15 times Davies as printed (0.06 in w.g./in). Cotton efficiencies are limited by the analysis.

**Rossano1955** ([NYO-1594](https://www.osti.gov/servlets/purl/4388279)), 1 row. 70 um saran, silver-coated to hold it at zero charge, 2.0 um methylene blue. No zero-charge result was given for the 35 um fibre.

**Bergman1980** ([16th DOE Air Cleaning Conf.](https://www.osti.gov/servlets/purl/6156165), printed pp 821-822; diameters from the [15th](https://www.osti.gov/servlets/purl/6275111), p 1070), 2 rows. Glass media with number-median 0.73 and 3.5 um (effective 1.34 and 4.98 um) in a pleated prefilter with electrodes, voltage off, 32 cm/s, NaCl 1.0 um MMAD. dP is the whole assembly. A finer grade (AF-3, 95.4%, 431 Pa, QF 7.1) is left out because no diameter is given.

## Read, but no rows

- **Dennis 1956, [NYO-4608](https://www.osti.gov/servlets/purl/4350532)**, Tables 4 and 6: six cottons, 9.4-15.5 um, three densities, 0.3 um CuSO4, 16.8 cm/s. Bed depth for the efficiency table is not stated, so QF is only relative. ln(1/P) per unit resistance at 98% porosity: 3.9 for 15.5 um, 2.5 for 13.4, 1.9-2.5 for 9.4-10.3. At 96%: 3.0, 2.1, 1.6-2.3.
- **First 1954, [NYO-1591](https://www.osti.gov/servlets/purl/4410391)**, Table III: cottons at 50.8 cm/s and equal dP (1 in w.g.). Efficiency 62% (15.5 um), 58% (13.4), 28-53% (9.4-10.3). Too fast.
- **Anderson, Magee & Jonas 1974** ([same volume as Kornberg](https://www.osti.gov/servlets/purl/4179572), Table I): DOP 0.26-0.32 um at 7-27 cm/s through glass mats of 0.62, 0.87 and 1.12 um, viscose of 12 and 17 um, and esparto. Full penetration table, but dP is only in Part II (paywalled, below). **Getting Part II would add six media from one lab.**
- **Hiraoka 1968** ([Kyoto](https://hdl.handle.net/2433/280733)): 40 and 80 um glass fibre grids. dP checked but never reported.
- Emi 1973 and 1977, Kimura 1969 (J-STAGE): single-fibre efficiency only, no dP.
- [NYO-4814](https://www.osti.gov/servlets/purl/4837322) (13.5 um glass): no filter dP. [NYO-512](https://www.osti.gov/servlets/purl/4407671) (LaMer): searched for fibre data, no usable diameter with dP found; not read in full.
- [DP-1297](https://www.osti.gov/servlets/purl/4636288): graded composite bed. [HW-52789](https://www.osti.gov/servlets/purl/7179123): no particle size. [LA-UR-77-834](https://www.osti.gov/servlets/purl/7091551): diameter ranges only. [LA-4650](https://www.osti.gov/servlets/purl/4035550), [KAPL-1088](https://www.osti.gov/servlets/purl/4367350): no diameter. [ORNL-4524](https://www.osti.gov/servlets/purl/4127516): two-component HEPA paper, dP given only as a range. [NYO-4809](https://www.osti.gov/servlets/purl/4269859) (Fibrafrax): inconsistent diameter, too fast.
- Lifshutz & Pierce ([567231](https://www.osti.gov/servlets/purl/567231)): image-only scan, not read.

## Sought, not obtained

Paywalled:
- Magee, Jonas & Anderson 1973, Environ. Sci. Technol. 7:1131 (dP for the mats above)
- [Lochboehler, Magee & Jonas 1972](https://doi.org/10.1021/es60068a003)
- [Ramskill & Anderson 1951](https://doi.org/10.1016/0095-8522(51)90013-X)
- [Dyment 1970](https://doi.org/10.1016/0021-8502(70)90029-7)
- Chen 1955, Chem. Rev. 55:595; Thomas & Yoder 1956; Humphrey & Gaden 1955; Yeh & Liu 1974 part II; Stern, Zeller & Schekman 1960; Kirsch & Fuchs
- Wong, Ranz & Johnstone 1956, J. Appl. Phys. 27:161 (its report version was used)

Site refused or was down:
- DTIC: AD0734825 (Jonas 1971), AD0600292, AD0294879, AD0294880, AD0469702, NRL 6054
- Loughborough theses: [Stenhouse 1973](https://repository.lboro.ac.uk/articles/thesis/_/9238469), [Harrop 1969](https://repository.lboro.ac.uk/articles/thesis/_/9238325), [Trottier 1996](https://repository.lboro.ac.uk/articles/thesis/_/9238010)
- [First & Hinds 1976](https://doi.org/10.1080/00022470.1976.10470230); URI theses Khan 1990 and Misra 1989; University of North Texas report copies (CAPTCHA)

OSTI has a record but no full text:
- [HW-28065](https://www.osti.gov/biblio/4352952) (Adley 1953), [Blasewitz & Judson 1955](https://www.osti.gov/biblio/4355611), [HW-30142](https://www.osti.gov/biblio/4344320), [COO-1248-32](https://www.osti.gov/biblio/4577536) (Yeh thesis), [NYO-4811](https://www.osti.gov/biblio/4140259), [NYO-4812](https://www.osti.gov/biblio/4013736), [AERE HP/M-43](https://www.osti.gov/biblio/4355985), [KAPL-1463](https://www.osti.gov/biblio/4377946)

Not located: Lee 1977 Minnesota thesis (the raw tables behind Lee1982), Dawson 1969, 1960s Kimura & Iinoya glass-mat papers, 12th AEC Air Cleaning Conf. volume 2 (packed fibre filters). Not tried: Lundgren & Gunderson 1976, EPA-600/2-76-192.

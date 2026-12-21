# Data-collection brief: quality factor vs fibre diameter

Question the dataset has to answer: at a fixed face velocity and a fixed particle size, does the
quality factor QF = ln(1/P)/dp (kPa^-1) of an UNCHARGED fibrous medium depend on fibre diameter,
and if so how? We do not have a preferred answer. Do not select data because it shows, or fails to
show, a trend. Record every medium a source reports that meets the criteria, including awkward ones.

## A row qualifies only if it has all of these
- fibre diameter: measured, nominal, or derivable (denier -> diameter etc.; say how)
- face velocity
- particle size (monodisperse, a count bin, or a photometric mass-weighted size with CMD/GSD)
- penetration or efficiency
- pressure drop of the same medium at a stated velocity (scale linearly to the test velocity if needed, and say so)
- medium mechanically filtering: glass, never-charged polymer, or discharged (IPA/ethanol/detergent/neutralised) polymer.
  Unknown charge state may be recorded but must be marked `unknown`.
- aerosol neutralised, or ambient/aged, or stated. Record which.
Useful extra: solidity (or thickness + basis weight + density so it can be computed). Get it whenever it exists.

Particle size of interest is 0.1-3 um, with 0.3, 0.5 and 1 um most valuable. Face velocity 0.1-30 cm/s.
Do not record penetration above 99.5% or below 1e-6, or where dp is below the instrument resolution.

## CSV columns (one file per pool, UTF-8, comma-separated, quote text containing commas)
source_key,medium_id,fibre_material,df_um,df_type,solidity,thickness_mm,basis_weight_gsm,media_charge,aerosol,aerosol_charge,dp_um,dp_type,velocity_cm_s,dP_Pa,penetration,location,read_method,notes

- source_key: FirstAuthorYear
- df_type: one of sem_count_mean, sem_other, nominal, bet, from_denier, davies_effective, other (explain in notes)
  Mark davies_effective whenever the diameter was itself back-calculated from pressure drop: that makes it circular for our purpose.
- media_charge: none | discharged | unknown
- aerosol_charge: neutralised | ambient | as_generated | unknown
- dp_type: mono_mobility | mono_aerodynamic | count_bin | photometric
- penetration: fraction, not percent
- location: table/figure/page
- read_method: table | text | digitised | derived
- Same medium at several velocities or sizes = several rows with the same medium_id.

## Rules
- Read the full text and take numbers from the table, text or figure itself. A search snippet or abstract is not a source.
- Say exactly what each quantity is. Past failures here: a basis weight recorded as a fibre diameter, a bag area recorded
  as a cartridge area. Re-read the column header and the units for every table you use.
- Check each medium for physical sense: Davies dp = 64*mu*L*U*a^1.5*(1+56a^3)/df^2, mu = 1.81e-5. If measured dp is more than ~3x
  away from it, look for a unit or transcription error, and note it if the number really is what the source says. Do not delete it.
- Digitised points: render the page at high resolution, calibrate on the axis ticks, and give an error estimate in notes.
- A failed fetch is not an answer. Try the publisher, PMC, OSTI, NTRS, DTIC, Semantic Scholar, CORE, HAL, theses, author pages,
  patents.google.com, archive.org, the built-in browser. No paywall circumvention, no Sci-Hub, no CAPTCHA solving. List what stayed walled.
- Save every PDF you use to `papers/` in the parent repo as <FirstAuthor>_<Year>_<short-title>.pdf.
- Python is via uv: `uv run --no-project --with pymupdf python -I script.py`. Put scripts and temporary files in your scratchpad, not the repo.
- Never put personal or project names in requests to outside services.
- Do not edit any other repo file, and do not commit.

## Deliverables
1. The CSV named in your prompt, in this folder.
2. `<pool>_notes.md` in this folder: one short paragraph per source (URL, what was tested, how diameter/solidity/size were
   defined, anything doubtful), then a list of sources sought but not obtained with links.
3. Final message: number of sources and rows, the range of fibre diameters covered, any same-lab comparison that varied fibre diameter
   with other things held fixed and what it showed, and problems. No general discussion.

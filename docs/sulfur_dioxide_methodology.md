# Sulfur dioxide calculation methodology — SONGA procedures

## Controlled procedure mapping

- ACC-003, update 17 (2025-10-21): official Monier-Williams; shrimp matrix; sample mass 50 ± 1 g; NaOH 0.01 N; visual endpoint straw-yellow persistent for at least 20 seconds.
- ACC-007, update 08 (2025-10-20): modified Monier-Williams using Büchi; internal equipment code 1842; program SO2 BASIC DIST; potentiometer LFQ-E-01; sample mass 20 ± 0.5 g; NaOH 0.01 N; 3% hydrogen peroxide receiver; endpoint pH 4.75–4.8.
- ACC-007 analytical blank is performed daily or whenever a method solution changes; blank is performed in duplicate and the duplicate blank variation must not exceed ±0.2 (as stated in the procedure).

## 1. ACC-003 official Monier-Williams

Controlled equation:

SO2 (mg/kg) = (32.03 * VNaOH * N * 1000) / Ps

Inputs: NaOH volume consumed to endpoint (mL), actual NaOH normality (eq/L), and actual sample mass (g), nominally 50 g.

ACC-003 presents this equation without an explicit blank subtraction. The software therefore does not subtract a blank for ACC-003. Any change requires an approved procedure revision.

## 2. ACC-007 modified Monier-Williams using Büchi

Controlled equation:

SO2 (mg/kg) = (32.03 * (VNaOH - VB) * N * 1000) / Ps

Inputs: sample NaOH titre (mL), analytical blank titre (mL), actual NaOH normality (eq/L), actual sample mass (g), nominally 20 g, and endpoint pH accepted from 4.75 to 4.80.

Near the endpoint, ACC-007 instructs titration dropwise, waiting approximately 5 seconds per drop around pH 4.5 and avoiding overshoot. The endpoint pH is method metadata and acceptance validation; it is not a multiplier in the calculation.

## 3. Büchi instrument configuration

The controlled procedure identifies the instrument as Büchi distiller, internal code 1842, and method/program SO2 BASIC DIST. It identifies the potentiometer as LFQ-E-01. The procedure does not state the manufacturer's commercial model designation; do not infer one.

## 4. Input and calculation safeguards

- Sample mass and NaOH normality must be finite and greater than zero.
- Sample and blank titre volumes must be finite and non-negative.
- Büchi blank titre cannot exceed sample titre.
- Büchi endpoint pH must be between 4.75 and 4.80 inclusive.
- Use the actual weighed sample mass, not the nominal mass, in calculations.
- Display the corrected titre for Büchi as VNaOH - VB.
- Do not apply blank subtraction to ACC-003 unless the controlled method is revised.

## 5. Quality-control requirements from ACC-003 / ACC-007

Both method procedures state:
- At least one duplicate of the same sample per work shift.
- Duplicate precision criterion: CVr ≤ 14.1%.
- Fortified sample: one per week using standard material and one quarterly using CRM/MRC.
- Recovery acceptance: 80–120%.
- Monthly intralaboratory comparison involving authorized analysts, assessed against method verification uncertainty.
- Interlaboratory testing according to the laboratory program.
- Control charts populated with duplicate results; results outside repeatability limits are repeated, and persistent failures trigger a nonconforming-work record (TNC).

ACC-007 additionally specifies:
- Analytical blank each day of analysis or whenever a method solution changes.
- Blank performed in duplicate; maximum variation ±0.2, otherwise repeat.
- Blank subtraction in the calculation.

PLAB-001 states that physicochemical duplicates are evaluated using CV% from the technical reference standard, and that at least one same-sample duplicate is required per shift for both Büchi and Monier.

## 6. Illustrative software checks

ACC-003: 0.75 mL NaOH, 0.010 N, 50.0 g gives 4.8045 mg/kg.

ACC-007: 0.35 mL sample titre minus 0.05 mL blank, 0.010 N, 20.0 g gives 4.8045 mg/kg.

These are arithmetic test fixtures, not experimental validation results or certified reference values.

## 7. Limitations

- The software calculation does not establish method validity, measurement uncertainty, recovery acceptance, or regulatory conformity.
- QC control limits and statistical calculations must follow the laboratory's controlled validation/verification data and approved procedures.
- Any discrepancy between this software and a controlled SOP must be resolved by technical review and change control before operational use.


## 8. Duplicate and fortification QC calculations

The ACC-003 and ACC-007 procedures specify a duplicate precision acceptance limit of CVr ≤ 14.1% and fortified-sample recovery of 80–120%.

The controlled procedure text reviewed states the CVr limit but does not show its equation. The software implementation in `quality_control.py` provisionally calculates the sample coefficient of variation for a pair of results (n=2):

`mean = (x1 + x2) / 2`

`s = sqrt(((x1 - mean)^2 + (x2 - mean)^2) / (n - 1))`

`CVr (%) = (s / mean) * 100`

The technical owner must verify this exact operational definition against the method validation/verification record or its referenced technical standard before routine accredited use. Until confirmed, the application must identify the calculated value as provisional and must not silently represent the formula as explicitly stated in ACC-003 or ACC-007.

For fortification:

`Recovery (%) = ((fortified result - unfortified result) / added SO2) * 100`

The result is accepted when it is between 80% and 120%, inclusive. All three inputs must use the same concentration basis (mg/kg SO2).

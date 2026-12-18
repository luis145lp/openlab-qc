# Sulfur dioxide calculation methodology

## Scope

This document describes two alkalimetric calculations that report sulfur dioxide (SO2) as mg/kg:

1. Official Monier-Williams: titration of the peroxide receiver using standardized sodium hydroxide, expressed using NaOH normality.
2. Modified Monier-Williams with steam distillation and pH-electrode endpoint: SO2 is absorbed in hydrogen peroxide and the receiver solution is titrated with standardized NaOH.

The second calculation is specifically the pH-electrode alkalimetric variant. It is not the separate BUCHI iodometric back-titration procedure that uses iodine in the receiver and sodium thiosulfate to titrate residual iodine.

## 1. Official Monier-Williams

Inputs:
- Sample NaOH consumption, mL.
- Reagent blank NaOH consumption, mL.
- Actual NaOH normality, eq/L.
- Sample mass, g (user's current procedure: 50 g).
- Standardization factor, dimensionless (default 1.000).

Equation:

SO2 (mg/kg) = (Vcorrected * N * f * 32.03 * 1000) / m

where Vcorrected = Vsample - Vblank. The factor 32.03 is the equivalent mass of SO2 in mg/meq.

## 2. Modified Monier-Williams, pH-electrode alkalimetric variant

Inputs:
- Sample NaOH consumption, mL.
- Reagent blank NaOH consumption, mL.
- NaOH molarity, mol/L.
- Sample mass, g (user's current procedure: 20 g).
- Titrant factor, dimensionless (default 1.000).
- Endpoint pH recorded from the controlled laboratory procedure.

Equation:

SO2 (mg/kg) = (Vcorrected * c * 64.0648 * f * 1000) / (2 * m)

where Vcorrected = Vsample - Vblank, c is NaOH molarity in mol/L, 64.0648 g/mol is the molar mass of SO2, and 2 is the acid-base valency.

The endpoint pH is method metadata and does not enter the stoichiometric equation. The correct endpoint must come from the laboratory's approved procedure; the software only checks that the entered pH is within 0–14.

Do not enter a normality value into a molarity field unless the concentration basis has been confirmed. For NaOH in this one-equivalent acid-base reaction, molarity and normality are numerically equal, but the field must match the laboratory's titrant record.

## Input validation

- Sample mass, titrant concentration, and titrant factor must be finite and greater than zero.
- Sample and blank titrant volumes must be finite and non-negative.
- Blank volume cannot exceed sample titrant volume.
- Büchi pH metadata must be finite and between 0 and 14.
- A zero corrected titrant volume is permitted and returns 0 mg/kg.

## Illustrative software checks

Monier-Williams: 0.75 mL sample titrant, 0.00 mL blank, 0.010 eq/L NaOH, 50 g sample gives 4.8045 mg/kg.

Modified Monier-Williams pH variant: 0.30 mL sample titrant, 0.00 mL blank, 0.010 mol/L NaOH, 20 g sample gives 4.80486 mg/kg.

These are arithmetic test fixtures, not certified reference results or experimental validation data.

## Limitations and review required before laboratory use

- Confirm the controlled method, exact endpoint pH, receiver composition, titrant identity/concentration basis, blank procedure, and any dilution or aliquot factors.
- If an aliquot rather than the full receiver is titrated, include the approved aliquot/dilution correction in a separately reviewed feature.
- This software does not determine method validity, uncertainty, recovery acceptance, or regulatory conformity.
- Do not upload confidential laboratory records or proprietary procedures.
- All outputs require independent technical review before operational use.

## References

- BUCHI, "Staying Fresh: Uncovering the Secrets of Sulfur Dioxide Analysis": https://www.buchi.com/en/blogs/shallot-holmes/staying-fresh-uncovering-secrets-sulfur-dioxide-analysis
- US Code of Federal Regulations, 21 CFR, optimized Monier-Williams method: https://www.govinfo.gov/content/pkg/CFR-2019-title21-vol2/html/CFR-2019-title21-vol2.htm

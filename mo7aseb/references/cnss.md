# CNSS — National Social Security Fund (self-employed regime)

## Legal framework

Self-employed worker regime. Affiliation with CNSS is mandatory for anyone running an independent activity: patente, majority SUARL manager, etc. [src: cnss.tn/fr/web/non-salarie/]

## Rate and base

- **Single rate: 14.71%** (covers old-age, disability, death, basic healthcare) [src: cleiss.fr/docs/cotisations/tunisie.html]
- **Base:** SMIG-48h × class coefficient × 2 (= monthly base)
- **2025 SMIG-48h CNSS base:** **508 TND/month** [src: cnss.tn — needs re-verification, see `data/cnss_classes.json`]

### Quarterly contribution formula

```
quarterly_contribution = SMIG_48h × class_coefficient × 2 × 14.71% × 3 months
```

Example, Class 1: 508 × 1 × 2 × 0.1471 × 3 ≈ **448 TND/quarter**

## The 10 classes (monthly base, indicative quarterly contribution)

| Class | Coeff | Monthly base (TND) | Quarterly (TND) |
|---|---|---|---|
| 1 | 1.0 | 508 | 448 |
| 2 | 1.5 | 762 | 673 |
| 3 | 2.0 | 1 016 | 897 |
| 4 | 3.0 | 1 524 | 1 345 |
| 5 | 4.0 | 2 032 | 1 793 |
| 6 | 5.0 | 2 540 | 2 241 |
| 7 | 7.0 | 3 556 | 3 138 |
| 8 | 10.0 | 5 080 | 4 482 |
| 9 | 14.0 | 7 112 | 6 275 |
| 10 | 18.0 | 9 144 | 8 068 |

[src: cnss_classes.json — coefficients 2–9 inferred from the pattern, classes 1 and 10 anchored to sources. REQUIRES MANUAL LEGAL VERIFICATION via direct cross-check with cnss.tn]

## How to choose the class — practical rule

- The self-employed worker **chooses the class** at initial affiliation.
- The choice is usually guided by declared income + desired retirement projection.
- **Class 1 (legal minimum):** minimal coverage, small retirement → default for low-income freelancers.
- **Class 7+:** recommended if income is above 50k TND/year and you want a real retirement.

> **Field reality:** most freelancers declare Class 1 regardless of their real revenue. Exposure to CNSS reassessment has been near zero historically, but it has been rising since 2024.

## Affiliation procedure

1. Go to the CNSS office of your governorate of residence.
2. Fill in the self-employed affiliation form.
3. Provide:
   - National ID card
   - RNE registration certificate (patente or company)
   - Class choice (changeable later via a separate procedure)
4. Receive your CNSS number.
5. First quarterly contribution due as of the next quarter.

## CIVP / Karama conflict

[src: cnss_classes.json — `civp_conflict`]

- Youth integration programs (**CIVP**, **Karama**, **AVIE**) typically require a **CNSS non-affiliation certificate**.
- Affiliating with CNSS as self-employed CLOSES access to these programs.
- **Classic catch-22:** by formalizing your activity, you lose access to hiring subsidies.

[REQUIRES MANUAL LEGAL VERIFICATION: confirm that the CIVP / Karama exclusion rule is still fully in force in 2026 — the law may have evolved]

## Regularization and penalties

- Late contributions: monthly late-payment surcharges.
- Detected non-affiliation: retroactive regularization possible for up to 4 years, plus penalties.
- Garnishment of your bank account is possible through administrative procedure.

## Legal optimization

1. **Controlled late affiliation:** as long as no activity is formally declared with the RNE or the tax office, there is no CNSS obligation — but this informal window is limited to the pre-formalization phase.
2. **Optimal class for retirement vs cost:** simulate via secu.tn/fr/calculateur-retraite-non-salaries.html.
3. **Salaried + self-employed combo:** double contribution is possible, but only one final retirement is calculated, on the most favorable base.

## Sources

- `data/sources.json` → `cnss-non-salaries`, `cleiss-tunisie-cotisations`, `smig-2025`
- `data/cnss_classes.json` → full table + `civp_conflict`

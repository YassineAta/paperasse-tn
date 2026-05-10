# IRPP — Personal income tax (Tunisia, 2026)

## 2026 brackets (2026 Finance Law)

[src: chaexpert.com/tunisie-loi-de-finances-2026 + jibaya.tn Note Commune 3/2025]

| Bracket (TND) | Rate | Cumulative tax cap (TND) |
|---|---|---|
| 0 – 5 000 | **0 %** | 0 |
| 5 001 – 20 000 | **26 %** | 3 900 |
| 20 001 – 30 000 | **28 %** | 6 700 |
| 30 001 – 50 000 | **32 %** | 13 100 |
| > 50 000 | **35 %** | — |

- **Minimum tax:** 45 TND/year (even if you are in the 0% bracket).
- **CSS** (Social Solidarity Contribution): 1% by default, **0.5% for 2025 income** (temporary reduction) — check whether the 2026 Finance Law renews it.

## Standard deductions before applying the scale

| Deduction | Amount (TND/year) |
|---|---|
| Head of household | 150 |
| Per dependent child (max 5) | 100 |
| Per dependent parent | 150 |
| Salaried CNSS contribution (employees) | 9.18% of gross |
| Self-employed CNSS contribution | 14.71% of the base |

## IRPP calculation — freelance dev example

**Assumptions:** gross revenue 60 000 TND/year, business expenses 8 000 TND, real regime, single with no children, CNSS Class 1 (448 TND/quarter × 4 = 1 792 TND/year).

```
Gross net profit       = 60 000 - 8 000 = 52 000 TND
- Deductible CNSS      = -1 792 TND
- Head of household    = 0 TND (single)
= Taxable income       = 50 208 TND

IRPP per bracket:
  0 - 5 000        → 0 %    → 0 TND
  5 001 - 20 000   → 26 %   → 3 900 TND
  20 001 - 30 000  → 28 %   → 2 800 TND
  30 001 - 50 000  → 32 %   → 6 400 TND
  50 001 - 50 208  → 35 %   → 73 TND
                    Total IRPP: 13 173 TND

+ CSS 0.5%        = 251 TND
= Total tax       = 13 424 TND (≈ 26.7% of taxable income)
```

> **Reality:** a real-regime freelance dev pays around 25–30% of net income in IRPP + CSS. Compared to the 3% forfaitaire on revenue, the real regime becomes worse as soon as revenue grows — but the forfaitaire is capped at 50k TND for services.

## Forfaitaire regime (reminder — see `patente.md`)

| Revenue (TND) | Tax |
|---|---|
| ≤ 10 000 | 100 TND/year (rural) or 200 TND/year (urban) |
| 10 001 – 100 000 (commercial / craft) or ≤ 50 000 (services) | **3% of revenue**, replacing IRPP |
| 2026 Finance Law reform | Flat forfaits 4 000 – 5 000 TND/year, −50% rural |

## Advance payments and filings

### Individual on real regime
- **Annual return:** before 25 April (BIC) / 25 May (BNC, freelance professions).
- **Advance payments:** 3 instalments (June, September, December) = 30% of the previous year's IRPP each.

### Forfaitaire regime
- **Single simplified annual return.**
- No advance payments.

### SUARL (reminder — IS, not IRPP)
- See `suarl.md` for IS and the tax bundle.

## Withholding tax (RAS) — important for freelancers

- Fees paid to a freelancer by a VAT-registered Tunisian company: **RAS 10%** (residents) or 15% (non-residents) — to be remitted to the tax office in the following month. [REQUIRES MANUAL LEGAL VERIFICATION: exact 2026 rates]
- This withholding is **creditable** against the final IRPP → do not forget to declare it.

## Sources

- `data/sources.json` → `irpp-bareme-2026`, `note-commune-3-2025`, `code-irpp-is`
- `data/irpp_brackets.json` → brackets + deductions
- `cnss.md` → deductible contributions

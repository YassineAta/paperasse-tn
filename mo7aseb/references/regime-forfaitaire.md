# Forfaitaire regime — eligibility, calculation, switching

## Who can use it?

[src: jibaya.tn — Note Commune N°27 + swiver.io/blog/regime-forfaitaire-tunisie]

- **Individuals** running a commercial, industrial, craft, or service activity.
- **Revenue cap:**
  - **100 000 TND/year**: commercial, industrial, craft
  - **50 000 TND/year**: services (dev, consulting, unregulated freelance professions)
- **Not eligible:**
  - Companies (SUARL, SARL, etc.) → IS is mandatory
  - Regulated professions (lawyers, doctors, expert-accountants) → specific scale
  - Systematic importers / exporters
  - Activities on the exclusion list (review annually)

> ⚠️ The caps have **not changed since 2012** — they have not been indexed to inflation. The 2026 Finance Law introduces a parametric reform (fixed 4–5k TND flat amounts) but does not raise the caps. [src: lapresse.tn/2025/09/14/tribune-quand-la-fiscalite-exclut-au-lieu-dinclure]

## How to compute the forfait — pre-2026 Finance Law rules

| Annual revenue | Tax |
|---|---|
| ≤ 10 000 TND | **100 TND/year** (rural, outside the municipality) or **200 TND/year** (urban) |
| 10 001 – 100 000 TND (commercial / craft) | **3% of revenue**, replacing IRPP |
| 10 001 – 50 000 TND (services) | **3% of revenue**, replacing IRPP |

## 2026 Finance Law reform

[src: businessnews.com.tn/2025/12/16 + sources.json id `lf-2026-forfaitaire-reform`]

- **Flat** forfaits between **4 000 and 5 000 TND/year** depending on the activity type.
- **50% reduction** for activities in rural areas.
- Revenue caps for eligibility remain the same.

[REQUIRES MANUAL LEGAL VERIFICATION: exact nomenclature of activities and their forfait bracket under 2026 Finance Law — consult the law published in the JORT 2025/2026 and the related DGI Note Commune]

## Accounting duties — forfaitaire regime

Minimal but real:
1. **Chronological revenue register** (paper or electronic) — invoice by invoice.
2. **Keep issued invoices** for 10 years.
3. **Simplified annual declaration** to the BCI.
4. **No VAT to collect** (you are not VAT-registered) — but **no VAT to deduct** on your purchases either.

## Pros and cons

### Pros
- Absolute simplicity.
- Zero or near-zero accounting cost.
- No VAT, no withholding, no advance payments.
- No balance sheet, no tax bundle.

### Cons
- **Revenue cap** → blocks growth.
- **No deductible VAT** → professional purchases are more expensive in net terms.
- **Professional image:** some B2B clients refuse invoices that have no VAT.
- **No usable 0% export option** (because there is no VAT in the first place).
- **Personal assets exposed** (you are still on patente status).

## When to switch to real

Triggers:
1. Revenue approaching or exceeding the cap → switch is **mandatory**.
2. Clients demand an invoice with deductible VAT → **voluntary** option to real.
3. Significant professional purchases (laptop, software) → the 19% VAT deduction can justify going real.
4. Service exports > 50% of revenue → better framed by a SUARL on real (VAT 0% on exports + recoverable VAT on purchases).

### Switching forfaitaire → real

- **Option** declared with the BCI before 1 April of the year of application.
- **Mandatory switch** as soon as you exceed the revenue cap (detected at IRPP filing N+1).
- The path back is hard: the real-regime option is usually **locked in** for several years [REQUIRES MANUAL LEGAL VERIFICATION: 2026 lock-in duration].

## Practical case — freelance dev decision

**Profile:** React dev, projected revenue 40 000 TND/year (services), single, spends 3 000 TND/year on tools (laptop, JetBrains, Figma).

| Option | Total annual cost | Risk |
|---|---|---|
| Patente forfaitaire | 3% × 40k = **1 200 TND** | Personal assets exposed, no recoverable VAT on the 3k of purchases |
| Patente real | IRPP scale ≈ 8–10k TND + CNSS Class 1 (1.8k) + accountant (1k) = **~11–13k TND** | Personal assets still exposed, but 570 TND of VAT becomes deductible |
| SUARL real | IS 20% × ~25k profit = 5k + manager CNSS + accountant + amortized setup costs = **~8–10k TND/year** | Personal assets protected, deductible VAT, stronger B2B image |

> **Optimal decision at this revenue level:** **patente forfaitaire**, unless the litigation risk is high or the B2B image need is strong → in that case SUARL despite the cost.

## Sources

- `data/sources.json` → `regime-forfaitaire-conditions`, `lf-2026-forfaitaire-reform`
- `data/irpp_brackets.json` → section `regime_forfaitaire`
- `patente.md` (legal status)
- `irpp.md` (real-regime alternative)

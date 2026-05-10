# Patente — sole-trader status (individual)

## What it is

"Patente" in Tunisia means running a commercial, industrial, craft, or service activity as an **individual**, without creating a separate legal entity. It is the simplest and fastest status to obtain. [src: proservy.com/creation-dentreprise/entreprise-individuelle-personne-physique-patente-tunisie]

## Key features

- **No separate assets** — Your personal wealth IS LIABLE for the activity's debts. This is the number-one anxiety for Tunisian freelancers. [src: emotional_anchor confirmed in Phase 2 OSINT]
- **Taxed under IRPP**, not IS. Patente profit is added to the rest of your household income.
- **Choice of tax regime:**
  - **Forfaitaire regime** if revenue ≤ 100 000 TND (commercial / craft) or ≤ 50 000 TND (services). [src: swiver.io/blog/regime-forfaitaire-tunisie]
  - **Real regime** is mandatory above those thresholds.

## Documents required (commercial register / RNE)

[REQUIRES MANUAL LEGAL VERIFICATION: exact 2026 list — it varies by activity]

Typically:
- Certified copy of national ID card.
- Lease or title of the premises.
- Declaration of existence with the local BCI (*Bureau de Contrôle des Impôts*).
- Registration with the RNE (*Registre National des Entreprises*) [src: registre-entreprises.tn].
- Municipal certificate (if the activity needs authorization).

## Approximate setup costs

| Item | Amount (TND) | Status |
|---|---|---|
| RNE patente registration | ~70–150 | [REQUIRES MANUAL LEGAL VERIFICATION] |
| Fiscal stamp on declaration of existence | 30 | partial |
| Late declaration of existence | 1 000 – 50 000 (penalty) | verified [src: irpp_brackets.json] |
| Annual municipal patente | varies by commune | unverified |

## Available tax regimes

### Forfaitaire regime (default, if you qualify)

- **Revenue ≤ 10 000 TND**: flat 100 TND/year (rural) or 200 TND/year (urban). [src: swiver.io]
- **Revenue 10 000 – 100 000 TND** (commercial / craft) or **≤ 50 000 TND** (services): 3% of revenue, replacing IRPP. [src: jibaya.tn — Note Commune N°27]
- **2026 Finance Law:** new flat amounts of 4 000 – 5 000 TND/year depending on activity, with a 50% reduction in rural areas. [src: businessnews.com.tn/2025/12/16]

### Real regime

Mandatory above the caps, or chosen by option. Full bookkeeping is required, IRPP is paid on the progressive scale. See `irpp.md`.

## Critical limitations

1. **No access to large public tenders** — many tender specs require a SARL or SUARL.
2. **No clean VAT 0% export invoice** without extra formalities (check on a case-by-case basis).
3. **Difficulty opening a freelance foreign-currency account.** Historically hard for patente holders. The December 2025 forex law was announced to ease this, but **its application decrees are not yet in JORT**, so the old constraints still apply in practice. [src: bct_circulars.json — `forex_deregulation_2025_announcement`]
4. **CIVP / Karama incompatibility** — joining CNSS as a self-employed worker closes access to these programs. [src: cnss_classes.json — `civp_conflict`]

## Patente vs SUARL — rule of thumb

| Criterion | Patente | SUARL |
|---|---|---|
| Expected revenue < 50k TND services | ✅ | ⚠️ overkill |
| High B2B litigation risk | ❌ personal assets exposed | ✅ |
| Selling to large companies / public tenders | ❌ often rejected | ✅ |
| Simple freelance foreign-currency account | ⚠️ historically hard; status quo still applies pending Dec 2025 decrees | ✅ |
| Annual accounting cost | 0 to 1 000 TND (forfaitaire) | 1 200 – 3 000 TND (real) |
| Time to register | 1–3 days | 7–21 days |

> **Practical rule for a TN freelance dev in 2026:** patente forfaitaire if expected revenue ≤ 50 000 TND/year with individual clients; SUARL as soon as you target serious B2B clients or revenue above 50 000 TND.

## Sources

- `data/sources.json` → entries: `proservy-patente`, `regime-forfaitaire-conditions`, `lf-2026-forfaitaire-reform`
- `data/irpp_brackets.json` → section `regime_forfaitaire`

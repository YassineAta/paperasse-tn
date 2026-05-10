# SUARL — single-shareholder limited liability company

## What it is

A commercial company with a single shareholder, with liability limited to the share capital. Legal framework: the **Code des Sociétés Commerciales (Law 2000-93, as amended)**, articles 148 and following. [src: jurisitetunisie.com/tunisie/codes/csc]

## Key features

- **Separate assets** — the shareholder's liability is LIMITED to the share capital contributed. This is the main reason people migrate from a patente.
- **Minimum share capital:** 1 000 TND (at least partially paid in at incorporation). [REQUIRES MANUAL LEGAL VERIFICATION: confirm 1 000 TND has not been revised by a recent Finance Law]
- **Subject to IS** (corporate income tax):
  - **25%** standard rate
  - **20%** if revenue < 500 000 TND [src: data/irpp_brackets.json + chaexpert.com/tunisie-loi-de-finances-2026]
  - **10%** for agriculture / fishing / craft
  - **0%** during the export incentive period (then 10%) — see `code-societes.md`

## Documents required to set up a SUARL

[src: proservy.com/creation-dentreprise/suarl + RNE]

1. **Articles of association** drafted in French (at least 3 copies, see `3adel-ichhad/references/statuts-suarl-clauses.md`).
2. **National ID card** of the sole shareholder (certified copy).
3. **Proof of registered office:**
   - Commercial lease, OR
   - Domiciliation with a licensed domiciliation company, OR
   - Property title.
4. **Capital blocking certificate** issued by a Tunisian bank.
5. **Declaration of existence** with the BCI (Bureau de Contrôle des Impôts).
6. **RNE registration.**
7. **Publication in the JORT** (legal notice, about 200–300 TND).
8. **CNSS affiliation** of the manager.
9. **Tax domiciliation** + getting the tax ID (matricule fiscal).

## Approximate total setup cost

| Item | Amount (TND) | Status |
|---|---|---|
| Minimum share capital | 1 000 | verified |
| RNE fees | 100–200 | partial |
| JORT publication | 200–300 | partial |
| Expert-accountant / notary setup fees | 500–1 500 | indicative |
| Various fiscal stamps | 30–100 | partial |
| **Total setup, excluding capital** | **~800–2 100 TND** | indicative |

[REQUIRES MANUAL LEGAL VERIFICATION: up-to-date 2026 RNE / JORT fees]

## Accounting and filing duties

- **Standard accounting:** legal journals, general ledger, trial balance, annual financial statements.
- **Bookkeeping** must be done by an expert-accountant OR a competent manager (above certain thresholds, a registered OECT expert-accountant is mandatory).
- **Filing of financial statements with the RNE** within 6 months after year-end (typically before end of June for a calendar-year fiscal year).
- **Tax filings:**
  - Monthly: withholding tax (RAS), VAT if registered.
  - Quarterly: IS advance payments (3 instalments).
  - Annual: employer's declaration (DAS), tax bundle (*liasse fiscale*).
- **CNSS filing** quarterly (manager + any employees).

## VAT

- A SUARL is automatically on the **real regime**, so VAT applies.
- Standard rate: **19%**.
- Reduced rates: **13%**, **7%**, or even **0%** (export of services) — see `tva-tn.md`.
- A **VAT suspension regime** is possible for fully exporting companies (Investment Code, Law 2016-71).

## Export benefits for a fully exporting SUARL

[src: code-incitations-investissement → tunisieindustrie.nat.tn]

- IS at 0% during the incentive period (duration to reconfirm against 2026 Finance Law).
- VAT suspended on imported equipment.
- Easier foreign-currency receipts.
- CNSS eligible for benefit regimes.

[REQUIRES MANUAL LEGAL VERIFICATION: exact 2026 incentive-period duration + the export-revenue threshold to qualify as "fully exporting"]

## SUARL vs SARL

| Criterion | SUARL | SARL |
|---|---|---|
| Number of shareholders | 1 | 2 to 50 |
| Minimum capital | 1 000 TND | 1 000 TND |
| Management | Single manager (often the shareholder) | Manager or co-managers |
| Conversion | Becomes SARL if a 2nd shareholder enters | Stays SARL |
| Articles of association | Simpler (no inter-shareholder rules) | Clauses on share transfers, majorities, etc. |

## When to switch from patente to SUARL

Concrete triggers:
1. **Revenue exceeds 50k TND** (services) or approaches 100k TND (commercial) → forfaitaire ceiling.
2. **A B2B contract that requires a legal entity** (public tender, large company, foreign platform).
3. **A materialized litigation risk** with a client (penalty clauses, dispute).
4. **Hiring planned** beyond 1–2 employees.
5. **Fundraising or partnership** on the horizon.
6. **You want easier access to Investment Code benefits.**

## Sources

- `data/sources.json` → `code-societes-commerciales`, `proservy-suarl`, `code-incitations-investissement`
- `data/irpp_brackets.json` → `is_rates`
- `3adel-ichhad/references/statuts-suarl-clauses.md` → articles of association template

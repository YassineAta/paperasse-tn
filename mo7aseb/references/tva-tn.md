# Tunisian VAT — rules for freelancers and SUARL

## 2026 rates

| Rate | Applies to |
|---|---|
| **19%** (standard) | Intellectual services, dev, consulting, sale of standard goods |
| **13%** | Hotels, tourist transport, etc. |
| **7%** | Medicines, processed agricultural products, public transport |
| **0%** | Exports of goods AND services to non-residents |
| Exempt | Medical, education, financial, etc. (no deduction right) |

## Registration threshold

- **Patente on forfaitaire:** NOT VAT-registered (the 3% forfait replaces it).
- **Patente on real:** VAT-registered from the first TND invoiced.
- **SUARL:** VAT-registered by default.

## VAT invoicing — mandatory mentions

[REQUIRES MANUAL LEGAL VERIFICATION: exact list of mandatory mentions on a compliant invoice — check the VAT Code + the 2024/2025 ministerial order on electronic invoicing]

Standard mentions to include:
1. The word "Facture" + a sequential number.
2. Issue date.
3. Issuer identification: company name, address, full **tax ID** (8 digits + letter + 3 digits + letter + letter), RNE number.
4. Client identification: name / company name, address, tax ID if VAT-registered.
5. Precise description of the goods or service.
6. Quantity, unit price (excl. VAT), total excl. VAT.
7. VAT rate and VAT amount.
8. **Total incl. VAT in figures AND in words.**
9. Payment terms and deadline.
10. **Fiscal stamp:** 1 TND per invoice (unless exempt) — for paper invoices.

## Service export — 0% rate

**Key topic for the Tunisian freelance dev:**
- A service rendered to a **non-resident client** (foreign company, Upwork platform, etc.) is treated as a **service export**.
- VAT rate: **0%** (with deduction right if you are on real regime).
- Mandatory invoice mentions: "VAT not applicable — export of services" + **reference to the applicable article of the VAT Code** + foreign client identification + proof of non-TN domiciliation.

[REQUIRES MANUAL LEGAL VERIFICATION: exact VAT Code article for service exports — often cited as art. 11, but confirm against the current code]

### Supporting documents to keep (service export)

- Contract or purchase order.
- Proof of payment (bank statement showing foreign-currency credit from abroad).
- Email exchanges with the client.
- Client domiciliation (foreign company registration extract or equivalent).

→ See `bct-shield/references/compte-devises.md` for the banking side (PPR Devises account, BCT compliance).

## Deductible VAT — real regime

- VAT paid on professional purchases (IT gear, software, real expenses) → **deductible** if the activity grants a deduction right.
- Recovery via the monthly declaration (form B12).

## VAT filings

| Regime | Frequency | Deadline |
|---|---|---|
| Real | Monthly | 28th of the following month |
| Forfaitaire (if applicable) | Simplified quarterly | 28th of the month after the quarter |

## Practical case — freelance dev exporting in USD

Assumption: freelance SUARL, 5 000 USD service for a US client, paid via Upwork.

- Invoice issued: total **5 000 USD excl. VAT** + VAT **0%** ("VAT not applicable — export of services, art. X of the VAT Code").
- TND equivalent booked at the daily rate on the transaction date.
- Professional purchases (laptop, software) with 19% VAT paid → **deductible** if SUARL on real regime.
- The VAT balance is often **in credit** for a pure service exporter → a **VAT refund** is possible through a specific procedure (long, around 12–18 months).

## Sources

- `data/sources.json` → `code-irpp-is`, `ministere-finances`
- `bct-shield/references/compte-devises.md` (forex side)
- `bct-shield/references/bct-circulaires.md` (Circular 2025-13)

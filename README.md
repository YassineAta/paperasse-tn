# paperasse-tn

> **Tunisian paperwork, decoded.** Open-source Claude Skills that do what your fiduciaire charges you 1 500 TND/year to half-do — and explain the parts they never explain.
> Fork of [`romainsimon/paperasse`](https://github.com/romainsimon/paperasse) (FR) — rebuilt for Tunisia.
> **License:** MIT. **Working language:** English (B2). **State-facing output:** French (because the RNE clerk reads French).

---

## Why this exists

If you're a Tunisian developer, designer, or freelancer, you have lived this:

- You ask **five different fiduciaires** the same question. You get **five different answers**, and not one of them shows the calculation.
- You read the **2026 Finance Law** and discover that the forfaitaire scheme you've been on for years has a service cap of **50 000 TND**, not 100 000. Your fiduciaire never mentioned it.
- You get **3 000 EUR/month from Deel** and nobody — not your bank, not your accountant, not the Facebook groups — can tell you the actual rule.
- Tunisia announced a **forex deregulation in December 2025** and the entire internet acts as if you can now hold euros freely. **You can't yet.** The application decrees (اوامر ترتيبية) haven't been gazetted. The old 1976 Code des Changes is still in force in practice.
- You ask the RNE clerk if your **"AI Automation Agency"** can be registered as such. He stares at you. He needs a **NAT code**. You don't know what NAT is.

That gap — between what's on paper, what's in force, and what an actual clerk will accept on Tuesday morning — **is the rente**. Tunisian information asymmetry has a market price: about **800 to 2 000 TND per year per freelancer**, paid to people who often cut-and-paste from the same outdated PDF you could read yourself.

**paperasse-tn breaks that rente for 95% of standard freelancer cases.** It will not replace a notary or an OECT-registered accountant for complex setups. It will save you from the surprise audit, the rejected RNE filing, the frozen account, and the conversation where your bank tells you that you must convert your USD "now" because of "a rule" they can't cite.

---

## The three skills

| Skill | Role | Reference language | Output language |
|---|---|---|---|
| [`mo7aseb/`](./mo7aseb/) | TN Accountant AI — IRPP, IS, VAT, CNSS, forfaitaire vs real, invoicing | English | English explanations · French invoices |
| [`bct-shield/`](./bct-shield/) | TN Forex Compliance — BCT circulars, PPR Devises, EOR platforms (Deel/Remote/Payoneer), tech imports | English | English explanations · French invoices |
| [`3adel-ichhad/`](./3adel-ichhad/) | TN Notary / Counsel AI — Code des Sociétés, SUARL articles, RNE filing, NAT activity codes | English | English explanations · French articles of association |

Every skill follows the same shape (the paperasse pattern): a short `SKILL.md`, a heavy `references/` library, structured `data/` JSON, ready-to-fill `templates/`, and `evals/` golden cases.

---

## What the skills actually catch (stress-test results)

### 1. The Upwork / Deel trap — `bct-shield`
- Distinguishes the **four buckets** of foreign-currency inflow: EOR employment vs EOR contractor vs marketplace vs pure rail. They have **different tax and BCT consequences**, and no online guide separates them properly.
- Refuses to repeat the headline that "the forex rule is gone since December 2025". It is **announced, not enforceable** — and tells you to check JORT for the application decrees every week.
- Cites **Circular 1993-13** (the regime still in force), **Circular 2025-13** (120-day repatriation for goods exporters), and **Circular 2026-04** (the import-restriction annex that can block your laptop order at the bank, even if customs would clear it).

### 2. The patente trap — `mo7aseb`
- Catches the **services vs commercial** forfaitaire cap split. Devs and freelance services have a **50 000 TND** cap. Most online posts cite the 100 000 TND cap (which is for commercial / craft). At 95k TND, you are not "approaching the limit" — you have been ineligible for the whole fiscal year.
- Computes the actual **IRPP delta** between your forfaitaire 3% and the real-regime scale. Numbers in dinars, every bracket shown.
- Tells you when **SUARL** starts to beat patente on net cost and personal-asset protection.

### 3. The RNE rejection trap — `3adel-ichhad`
- Refuses to draft an object clause without a **NAT activity code** from the Tunisian INS Nomenclature (NACE Rev. 2 aligned). Marketing labels like "AI startup", "SaaS", "agentic" do **not pass the clerk** on their own.
- Curated NAT subset for tech (sections 62, 63, 70, 74, 85) with **recommended code combinations** per profile: solo freelance dev, AI automation agency, SaaS product studio, indie game studio, design+code freelancer, training side gig.
- Drafts French articles of association compliant with the Code des Sociétés Commerciales (Law 2000-93), with the right CSC article references, anti-friction checklist, and a mandatory `[REQUIRES NOTAIRE SIGNATURE]` block at the end.

---

## Quick start

### Use it as a Claude Skill (Claude Code, Claude.ai with a skills runner)

```bash
git clone https://github.com/YassineAta/paperasse-tn
cd paperasse-tn
```

Point your skill loader at `marketplace.json`. Three skills, three slugs: `mo7aseb`, `bct-shield`, `3adel-ichhad`.

Each skill expects a filled `templates/company.example.json` — copy it to `company.json` and fill in your matricule fiscal, RNE number, sector, projected revenue, planned regime. The skill loads this on every call.

### Or just read the markdown

Half the value is **the references library itself**. You can read it without running any agent:

- `bct-shield/references/bct-circulaires.md` — the BCT regime, in force vs announced
- `bct-shield/references/eor-platforms.md` — Deel/Remote/Payoneer decision tree
- `mo7aseb/references/regime-forfaitaire.md` — when the 50k cap kills you
- `mo7aseb/references/cnss.md` — the 10-class system and the SMIG multiple
- `3adel-ichhad/references/nomenclature-nat.md` — NAT codes the RNE clerk expects
- `3adel-ichhad/references/statuts-suarl-clauses.md` — full SUARL articles template

---

## Triple fact-check protocol

Every law, every number, every circular comes with one of three markers:

| Marker | Meaning |
|---|---|
| Inline `[src: <url or JORT N°-YYYY>]` | Verified against a primary source on the `last_checked` date in `data/sources.json` |
| `[REQUIRES MANUAL LEGAL VERIFICATION: <what>]` | We have not been able to verify this specific point against a primary source — **do not rely on it without checking** |
| `[REQUIRES NOTAIRE SIGNATURE]` | Standard end-block on every drafted legal document — never skip the notary review |

There is also `[NAT CODE UNRESOLVED]` for cases where the agent could not match the activity to a code in `data/nat_codes.json`.

Run `python evals/check_sources.py` to verify the source URLs are live.

---

## What this is NOT

- ❌ **Not a replacement for a registered expert-accountant (OECT).** Use this to ask sharper questions and stop overpaying for boilerplate. For audited financials, M&A, complex setups, in-kind contributions, or anything subject to a regulated activity, **pay a professional**.
- ❌ **Not legal advice.** Especially in cases where multiple competing rules exist (e.g. CIVP / Karama eligibility while affiliating to CNSS).
- ❌ **Not a guarantee.** Tunisian law changes. The 2026 Finance Law alone introduced parametric reforms to the forfaitaire. Treat this repo as a current-snapshot reference and check the markers.
- ❌ **Not an opposition project.** This is infrastructure: open-source markdown that any Tunisian dev, fiduciaire, or institution can use, fork, or extend. MIT licensed.

---

## Contributing

Contributions of three kinds, in priority order:

1. **Verification.** Pick a `[REQUIRES MANUAL LEGAL VERIFICATION]` marker, cross-check it against the JORT / BCT / DGI / INS primary source, update `data/sources.json` with the verified URL and `last_checked` date, then remove the marker.
2. **New eval cases.** Add to `evals/cases/<skill>.yaml`. Real freelancer scenarios from your own life, anonymised. The harder, the better.
3. **New references.** Especially `mo7aseb/references/regularisation.md` (how to clean up a missed forfaitaire ineligibility), more EOR platforms, regulated-activity tables.

PRs welcome. Discussions for the architecture-level debates.

---

## Credits

- Upstream: [`romainsimon/paperasse`](https://github.com/romainsimon/paperasse) — the original FR Claude Skills repo. The architecture (SKILL.md + references/ + evals/), the prompting conventions, and the eval harness are inherited from there. MIT, with thanks.
- Tunisian primary sources used: Code des Sociétés Commerciales (Law 2000-93), Code des Changes (1976), BCT circulars (1993-13, 2025-13, 2026-04), Code IRPP-IS, Code TVA, Loi de Finances 2026, INS Nomenclature des Activités, JORT.
- Maintained by Tunisian devs and freelancers who got tired of paying for half-answers.

---

## License

MIT. Use it. Fork it. Improve it. The whole point is that this kind of information should not be a paywall.

**No warranty, no professional substitution.** Read the [`LICENSE`](./LICENSE) file in full — particularly the legal disclaimer.

---

## Status

- **Version:** 0.2.0
- **State:** functional reference + ready-to-run agent. Eval harness in `evals/` with golden cases. Sources audit via `evals/check_sources.py`.
- **Next major:** when the December 2025 forex application decrees land in JORT, rewrite `bct-shield/references/bct-circulaires.md` and the EOR cheat-sheet. Watch this space.

> If a Tunisian fiduciaire is reading this and wants to argue: open an issue. Bring receipts. We update with sources, not vibes.

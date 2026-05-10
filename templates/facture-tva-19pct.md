# Template — Facture Locale Standard (TVA 19%)

> Format-canon : PDF avec mentions obligatoires Code TVA. Si entreprise dans périmètre e-facture obligatoire, passer par la plateforme nationale au lieu de ce template.

---

```
═══════════════════════════════════════════════════════════════════
                            FACTURE
                     N° {NUM_FACTURE_SEQUENTIEL}

  Date d'émission     : {DATE_EMISSION}
  Date d'échéance     : {DATE_ECHEANCE}
═══════════════════════════════════════════════════════════════════

ÉMETTEUR
─────────
  Raison sociale     : {EMETTEUR_RAISON_SOCIALE}
  Forme juridique    : {EMETTEUR_FORME}
  Adresse            : {EMETTEUR_ADRESSE}
  Matricule fiscal   : {EMETTEUR_MATRICULE_FISCAL}
  RNE                : {EMETTEUR_RNE_NUMERO}

CLIENT
──────
  Raison sociale     : {CLIENT_RAISON_SOCIALE}
  Adresse            : {CLIENT_ADRESSE}
  Matricule fiscal   : {CLIENT_MATRICULE_FISCAL}      (si assujetti TVA)

─────────────────────────────────────────────────────────────────────

PRESTATIONS / BIENS

┌──────┬─────────────────────────────────────┬─────┬──────────┬──────────┐
│ Ligne│ Description                         │ Qté │ PU HT (DT)│ HT (DT)  │
├──────┼─────────────────────────────────────┼─────┼──────────┼──────────┤
│  1   │ {DESC_LIGNE_1}                      │ {Q1}│ {PU1}    │ {T1}     │
│  2   │ {DESC_LIGNE_2}                      │ {Q2}│ {PU2}    │ {T2}     │
└──────┴─────────────────────────────────────┴─────┴──────────┴──────────┘

                                Total HT          : {TOTAL_HT} DT
                                TVA 19%           : {TOTAL_TVA} DT
                                                    ──────────────
                                TOTAL TTC         : {TOTAL_TTC} DT
                                Timbre fiscal     : 1 DT (si applicable)
                                                    ──────────────
                                NET À PAYER       : {NET_A_PAYER} DT

Montant en lettres : {NET_A_PAYER_EN_LETTRES} dinars tunisiens.

─────────────────────────────────────────────────────────────────────

MODALITÉS DE PAIEMENT

  • Devise              : DT (Dinar tunisien)
  • Mode                : {MODE_PAIEMENT}    (chèque / virement / espèces / carte)
  • IBAN (si virement)  : {EMETTEUR_IBAN}
  • Référence           : FACT-{NUM_FACTURE_SEQUENTIEL}
  • Délai               : {DELAI_PAIEMENT_JOURS} jours
  • Pénalité retard     : {TAUX_PENALITE}% par mois

═══════════════════════════════════════════════════════════════════

Émis par : {EMETTEUR_RAISON_SOCIALE} — {EMETTEUR_MATRICULE_FISCAL}
Date     : {DATE_EMISSION}

Signature et cachet :


_______________________________
```

---

## Cas particuliers

### Vente à un assujetti TVA (B2B local)

- Mentionner le matricule fiscal du **client**
- Le client peut **récupérer** la TVA 19% si sa propre activité ouvre droit à déduction

### Vente à un particulier (B2C)

- Pas obligation de matricule fiscal client
- TVA reste 19% si le bien/service n'est pas exonéré

### Facture régime forfaitaire (rappel)

> Le régime forfaitaire **n'est pas assujetti à la TVA**. Si l'émetteur est en régime forfaitaire, **NE PAS facturer de TVA** et mentionner "TVA non applicable — régime forfaitaire (article ___ Code IRPP)". [REQUIRES MANUAL LEGAL VERIFICATION: article exact]

## Checklist anti-friction

- [ ] Numéro séquentiel sans rupture
- [ ] Matricule fiscal émetteur complet
- [ ] Description précise (pas de "divers" ou "services" trop vague)
- [ ] TVA 19% calculée sur HT exact (pas sur TTC)
- [ ] Total en chiffres ET en lettres
- [ ] Timbre fiscal 1 DT mentionné si facture papier
- [ ] Conservation 10 ans pour archive fiscale

## Référence

- `mo7aseb/references/tva-tn.md`
- `data/output_formats.json` → `facture_papier`

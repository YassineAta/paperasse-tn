# Template — Facture Export de Services (TVA 0%)

> Format-canon : ce template génère un **PDF** (via export markdown→PDF) avec toutes les mentions obligatoires + clause TVA 0% export services. Pour les entreprises concernées par l'obligation e-facture, NE PAS utiliser ce template directement — passer par la plateforme nationale.
>
> Variables `{VAR}` à compléter avant émission.

---

```
═══════════════════════════════════════════════════════════════════
                            FACTURE
                     N° {NUM_FACTURE_SEQUENTIEL}

  Date d'émission     : {DATE_EMISSION}
  Date d'échéance     : {DATE_ECHEANCE} ({DELAI_PAIEMENT_JOURS} jours)
═══════════════════════════════════════════════════════════════════

ÉMETTEUR
─────────
  Raison sociale     : {EMETTEUR_RAISON_SOCIALE}
  Forme juridique    : {EMETTEUR_FORME}    (ex: SUARL au capital de 1 000 DT)
  Adresse            : {EMETTEUR_ADRESSE}
  Matricule fiscal   : {EMETTEUR_MATRICULE_FISCAL}    (8c+L+3c+L+L)
  RNE                : {EMETTEUR_RNE_NUMERO}
  Code IBAN          : {EMETTEUR_IBAN_PPR_DEVISES}
  Code SWIFT/BIC     : {EMETTEUR_SWIFT}
  Email / Tel        : {EMETTEUR_EMAIL} / {EMETTEUR_TEL}

CLIENT (Non-résident)
─────────────────────
  Raison sociale     : {CLIENT_RAISON_SOCIALE}
  Adresse            : {CLIENT_ADRESSE}
  Pays               : {CLIENT_PAYS}
  ID fiscal étranger : {CLIENT_TAX_ID}    (VAT EU / EIN US / etc.)

─────────────────────────────────────────────────────────────────────

PRESTATIONS

┌──────┬─────────────────────────────────────┬─────┬──────────┬──────────┐
│ Ligne│ Description                         │ Qté │ PU HT    │ Total HT │
├──────┼─────────────────────────────────────┼─────┼──────────┼──────────┤
│  1   │ {DESC_LIGNE_1}                      │  {Q1}│ {PU1}    │ {T1}     │
│  2   │ {DESC_LIGNE_2}                      │  {Q2}│ {PU2}    │ {T2}     │
└──────┴─────────────────────────────────────┴─────┴──────────┴──────────┘

                                            Total HT       : {TOTAL_HT} {DEVISE}
                                            TVA (0%)       :          0,00 {DEVISE}
                                                             ──────────────────
                                            TOTAL TTC      : {TOTAL_TTC} {DEVISE}

Montant en lettres : {TOTAL_TTC_EN_LETTRES} {DEVISE}.

─────────────────────────────────────────────────────────────────────

⚖ MENTION FISCALE OBLIGATOIRE

   « TVA non applicable — exportation de services à un non-résident,
     conformément à l'article {ART_CODE_TVA} du Code de la TVA tunisien. »

   [REQUIRES MANUAL LEGAL VERIFICATION: article exact à compléter avant émission —
   typiquement art. 11 du Code TVA, mais à confirmer dans le code à jour]

─────────────────────────────────────────────────────────────────────

MODALITÉS DE PAIEMENT

  • Devise              : {DEVISE} (USD / EUR / GBP)
  • Compte récepteur    : Compte Personne Physique Résidente (PPR) en devises
                          chez {EMETTEUR_BANQUE}
  • IBAN                : {EMETTEUR_IBAN_PPR_DEVISES}
  • SWIFT/BIC           : {EMETTEUR_SWIFT}
  • Référence à indiquer: FACT-{NUM_FACTURE_SEQUENTIEL}
  • Délai               : {DELAI_PAIEMENT_JOURS} jours
  • Pénalité retard     : {TAUX_PENALITE}% par mois de retard (Code Commerce TN)

═══════════════════════════════════════════════════════════════════

Émis par : {EMETTEUR_RAISON_SOCIALE} — {EMETTEUR_MATRICULE_FISCAL}
Lieu     : {EMETTEUR_VILLE}, Tunisie
Date     : {DATE_EMISSION}

Signature et cachet de l'émetteur :


_______________________________
```

---

## Checklist anti-friction (pré-émission)

- [ ] Numéro de facture **séquentiel** sans rupture vs facture précédente
- [ ] Matricule fiscal de l'émetteur **complet** (8c + lettre + 3c + lettre + lettre)
- [ ] Devise cohérente avec le compte récepteur (USD facturé → IBAN compte USD, pas TND)
- [ ] Mention TVA 0% export services présente avec **article Code TVA cité**
- [ ] Total TTC en chiffres **ET** en lettres
- [ ] Client non-résident identifié sans ambiguïté (raison sociale + pays + ID fiscal)
- [ ] Description prestation **précise** (pas "consulting" générique — auditeur BCT/Fisc peut tiquer)
- [ ] IBAN PPR Devises et SWIFT corrects (taper, ne pas auto-suggérer)
- [ ] Émission en double exemplaire — un pour archive 10 ans, un pour le client

## Pièces à archiver (audit BCT/Fisc)

1. Cette facture (PDF + papier signé)
2. Contrat ou bon de commande client (langue originale)
3. Traduction certifiée si contrat non FR/AR
4. Avis de crédit bancaire à réception du paiement
5. Relevé de la plateforme intermédiaire (Upwork, Payoneer, etc.) si applicable
6. Échanges email pertinents

## Référence

- `mo7aseb/references/tva-tn.md` — règles TVA export services
- `bct-shield/references/compte-devises.md` — PPR Devises
- `bct-shield/references/bct-circulaires.md` — cadre réglementaire 2025-13 et 2026-04
- `data/output_formats.json` → `facture_papier` et `facture_electronique_tn`

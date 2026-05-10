# TVA Tunisienne — règles freelance / SUARL

## Taux applicables 2026

| Taux | Applicable à |
|---|---|
| **19 %** (standard) | Services intellectuels, dev, conseil, vente biens standard |
| **13 %** | Hôtellerie, transport touristique, etc. |
| **7 %** | Médicaments, produits agricoles transformés, transport public |
| **0 %** | Exportations de biens ET de services à des non-résidents |
| Exonéré | Médical, éducation, financier, etc. (sans droit à déduction) |

## Seuil d'assujettissement

- **Régime forfaitaire patente** : NON-ASSUJETTI à la TVA (le forfait 3% est libératoire)
- **Régime réel patente** : assujetti dès le 1er DT facturé
- **SUARL** : assujettie d'office

## Facturation TVA — mentions obligatoires

[REQUIRES MANUAL LEGAL VERIFICATION: liste exacte des mentions obligatoires sur facture conforme — chercher dans Code TVA + Arrêté ministériel facturation électronique 2024/2025]

Mentions standard à inclure :
1. "Facture" + numéro séquentiel
2. Date d'émission
3. Identification émetteur : raison sociale, adresse, **matricule fiscal** complet (8 chiffres + lettre + 3 chiffres + lettre + lettre), code RNE
4. Identification client : nom/raison sociale, adresse, matricule fiscal si assujetti
5. Description précise du bien/service
6. Quantité, prix unitaire HT, montant HT
7. Taux TVA et montant TVA
8. **Total TTC en chiffres ET en lettres**
9. Modalités et délai de paiement
10. **Timbre fiscal** : 1 DT par facture (sauf exonération) — pour les factures papier

## Export de services — taux 0%

**Clé pour freelance dev tunisien** :
- Une prestation rendue à un **client non-résident** (entreprise étrangère, plateforme Upwork, etc.) est traitée comme **export de services**.
- Taux TVA : **0%** (avec droit à déduction si régime réel).
- Mentions obligatoires sur facture : "TVA non applicable — exportation de services" + **référence à l'article applicable du Code TVA** + identification client étranger + preuve de domiciliation hors TN.

[REQUIRES MANUAL LEGAL VERIFICATION: article exact Code TVA pour export de services — souvent cité art. 11 du Code TVA mais à confirmer dans le code à jour]

### Preuves à conserver (export services)

- Contrat ou bon de commande
- Justificatif paiement (relevé bancaire montrant réception devise depuis l'étranger)
- Échanges email avec client
- Domiciliation client (extrait Kbis étranger ou équivalent)

→ Voir `bct-shield/references/compte-devises.md` pour le pendant bancaire (Compte Devises PPR, conformité BCT).

## TVA déductible — pour régime réel

- TVA payée sur achats professionnels (matériel info, logiciels, frais réels) → **déductible** si activité ouvre droit à déduction.
- Récupération via déclaration mensuelle (formulaire B12).

## Déclarations TVA

| Régime | Périodicité | Échéance |
|---|---|---|
| Réel | Mensuelle | 28 du mois suivant |
| Forfaitaire (si applicable) | Trimestrielle simplifiée | 28 du mois suivant le trimestre |

## Cas pratique freelance dev export USD

Hypothèse : freelance SUARL, prestation 5 000 USD pour client US, paiement Upwork.

- Facture émise : Total **HT 5 000 USD** + TVA **0 %** ("TVA non applicable — exportation de services, art. X Code TVA")
- TND équivalent comptabilisé au taux du jour de l'opération.
- Achats pros (laptop, logiciel) avec TVA payée 19% → **déductible** si SUARL régime réel.
- Solde TVA souvent **créditeur** pour exportateur de services pur → **remboursement TVA** possible via procédure spécifique (long, ~12-18 mois).

## Sources

- `data/sources.json` → `code-irpp-is`, `ministere-finances`
- `bct-shield/references/compte-devises.md` (volet change)
- `bct-shield/references/bct-circulaires.md` (circulaire 2025-13)

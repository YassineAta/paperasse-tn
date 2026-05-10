# Compte Devises — instruments pratiques pour freelancer tunisien

## Pourquoi ouvrir un compte devises

Post-dérégulation déc 2025 : le freelance tunisien peut **recevoir et conserver** des devises sans conversion forcée. L'instrument bancaire dédié est le **Compte Personne Physique Résidente (PPR) en devises** ou en dinars convertibles.

Avantages :
- Recevoir USD/EUR sans subir le spread défavorable de conversion auto
- Conserver des devises pour paiements internationaux (SaaS, cloud, plateformes étrangères)
- Convertir au taux choisi (moment opportun)
- Plus de sécurité contre la dépréciation du dinar

## Compte PPR Devises — caractéristiques

[src: bna.tn — compte-personne-physique-residente-en-devises-ou-en-dinars-convertibles]

| Caractéristique | Valeur |
|---|---|
| Public | Tout résident tunisien (personne physique) |
| Devises acceptées | USD, EUR, GBP, autres devises convertibles |
| Source autorisée | Revenus d'exportation services, revenus étrangers, transferts familiaux étrangers, etc. |
| Convertibilité vers étranger | Oui, sous conditions BCT (motif justifié) |
| Conversion vers TND | À la demande, au taux interbancaire du jour |
| Frais de tenue | Variables selon banque (souvent 10-50 DT/trim) |
| Carte associée | Carte internationale possible (carte technologique pour paiements en ligne) |

## Banques offrant des PPR Devises

| Banque | URL produit | Note |
|---|---|---|
| BNA | http://www.bna.tn/fr/compte-personne-physique-residente-en-devises-ou-en-dinars-convertibles.755.html | Référence canonique trouvée |
| BIAT | biat.com.tn (chercher "compte devises") | [REQUIRES VERIFICATION] |
| Attijari Bank | attijaribank.com.tn | [REQUIRES VERIFICATION] |
| ATB | atb.tn | [REQUIRES VERIFICATION] |
| Amen Bank | amenbank.com.tn | [REQUIRES VERIFICATION] |
| BTK | btknet.com | [REQUIRES VERIFICATION] |

> Astuce comparative : appeler 2-3 banques avant ouverture pour comparer **frais de tenue + commissions virement reçu + grille de conversion (spread vs interbancaire)**.

## Procédure d'ouverture

1. RDV avec le conseiller bancaire
2. Pièces à fournir :
   - CIN + justificatif domicile
   - Attestation d'inscription RNE (patente ou société)
   - Source de revenu prévue (contrat freelance, attestation client, plateforme)
   - Pour SUARL : statuts + extrait RNE + PV nomination gérant
3. Premier dépôt (souvent symbolique : 100 EUR/USD)
4. Signature convention compte + activation
5. Délai : 7-15 jours ouvrés

## Carte technologique

[REQUIRES MANUAL LEGAL VERIFICATION: plafond carte technologique freelancer 2026 — historiquement 6 000 DT/an mais a évolué]

- Carte associée au compte permettant les paiements en ligne en devise
- Utile pour : abonnements SaaS, AWS/cloud, achats logiciels étrangers
- Plafond annuel imposé par la BCT (varie selon profil)
- Conversion automatique au taux du jour si retrait depuis compte TND

## Plateformes de paiement freelance — workflow recommandé

### Option A — Payoneer (la plus utilisée par les freelancers TN)

1. Créer compte Payoneer (gratuit)
2. Lier à Upwork / Fiverr / autres plateformes → réception USD
3. Demander Payoneer → virement vers ton **compte PPR Devises** tunisien
4. Frais : ~3 USD par virement + spread 1-2%
5. Délai : 2-5 jours ouvrés

### Option B — Wise (anciennement TransferWise)

- Pas de compte multidevises pour résidents TN (limité par Wise)
- Mais utilisable pour **recevoir** SWIFT direct → ton PPR Devises
- Frais plus bas que Payoneer dans certains cas

### Option C — Virement SWIFT direct

- Client paie directement vers ton compte PPR Devises via SWIFT
- Frais : 25-50 EUR par virement reçu + spread bancaire
- Délai : 2-7 jours ouvrés
- **Le plus propre** pour audit BCT/Fisc

### Option D — Deel / Remote / autres EOR

- Plateformes "Employer of Record" — verse en USD/EUR
- Workflow identique à Payoneer
- Avantages : contrat de travail auto-généré, conformité fiscale source

### Option E — Stripe

- **Non disponible en Tunisie** au 2026-05 pour les freelancers TN résidents [REQUIRES MANUAL LEGAL VERIFICATION: confirmer statut Stripe TN à jour]
- Workarounds : Stripe Atlas (entité US), mais complications fiscales

## Conformité fiscale — déclaration des revenus en devises

⚠️ **Recevoir en devises ne dispense PAS de l'IRPP/IS**

- Convertir le montant brut au TND au taux du jour de l'opération
- Déclarer dans la déclaration annuelle IRPP (régime réel) ou IS (SUARL)
- Conserver toutes pièces justificatives 10 ans

## Audit BCT — risque réel

- La BCT peut demander à l'intermédiaire agréé (banque) de justifier l'origine de fonds entrants.
- Banque demande au titulaire de produire les pièces (contrat, facture, etc.) sous 10-30 jours.
- Si justification insuffisante : compte peut être bloqué jusqu'à régularisation, ou fonds restitués à l'expéditeur.

**Best practice** :
1. Ouvrir compte PPR Devises dès début d'activité (pas après réception du 1er paiement)
2. Informer la banque du type d'activité (freelance dev export services)
3. Garder factures + contrats organisés par client
4. Convertir périodiquement (vs accumuler des sommes énormes en devises qui attirent l'attention)

## Sources

- `data/sources.json` → `bna-compte-devises-ppr`, `tunisia-forex-deregulation-dec-2025`
- `data/bct_circulars.json` → `compte_devises_ppr`
- `bct-circulaires.md` (cadre réglementaire)

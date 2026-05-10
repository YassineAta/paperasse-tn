# Circulaires BCT — réglementation change pertinente freelancer/exportateur

## Cadre général

La **Banque Centrale de Tunisie (BCT)** émet des **circulaires** qui régissent les opérations de change et les flux financiers transfrontaliers. Les freelancers recevant des paiements en devises sont soumis à ce cadre.

📌 **PIVOT MAJEUR — décembre 2025** : la Tunisie a **aboli une règle vieille de 50 ans** qui forçait la conversion immédiate des devises en TND. Les freelancers tech peuvent désormais **recevoir et conserver** des devises sans conversion forcée. [src: launchbaseafrica.com/2025/12/04 + sources.json id `tunisia-forex-deregulation-dec-2025`]

> ⚠️ **L'essentiel de l'information en ligne (forums Reddit, blogs <2025, posts Facebook) est OBSOLÈTE.** Toute réponse sur la BCT et les comptes devises doit citer cette date pivot et signaler que la situation a fondamentalement changé.

## Circulaires clés 2025-2026

### Circulaire 2025-13 (27 octobre 2025) — règlement importations/exportations

[src: lapresse.tn/2025/11/06 + lucapacioli.com.tn/blog/bct-circular-2025-13]

**Scope** : exportateurs de **marchandises** (biens physiques).

Dispositions :
- Paiement par **tout moyen de règlement** dans **120 jours** dès expédition.
- Délais 121-360 jours possibles si :
  - Garantie par une banque non-résidente, OU
  - Crédit documentaire irrévocable, OU
  - Standby Letter of Credit (SBLC), OU
  - Traite garantie par établissement étranger.

**Relevance freelancer** : indirecte (la circulaire vise les biens). Mais signale le cap général BCT vers la libéralisation.

### Circulaire 2025-10 (PDF intégral disponible)

URL : https://www.bct.gov.tn/bct/siteprod/documents/Cir_2025_10_fr.pdf

[REQUIRES MANUAL LEGAL VERIFICATION: lire PDF intégral pour extraire dispositions exactes. La numérotation 10 est antérieure à 13 — concerne probablement un autre volet (intermédiaires agréés, etc.)]

### Circulaire 2025-03 (PDF intégral disponible)

URL : https://www.bct.gov.tn/bct/siteprod/documents/Cir_2025_03_fr.pdf

[REQUIRES MANUAL LEGAL VERIFICATION: idem]

### Circulaire 2026-04 — restrictions importations produits non prioritaires ⚠️

[src: challenges.tn — BA7ATH-discovered]

**Scope** : importateurs — restrictions accès devises pour produits considérés "non prioritaires".

Dispositions :
- Liste annexée vaste de produits dont l'importation est restreinte au regard de l'allocation de devises bancaires.
- Effet : la banque peut **refuser** un transfert international pour un produit listé non prioritaire, même si la douane l'autoriserait.

**Relevance freelancer** : **DIRECTE et critique**. Si vous voulez importer un laptop, GPU, équipement tech, vérifiez la liste annexée 2026-04 AVANT commande.

[REQUIRES MANUAL LEGAL VERIFICATION: confirmer si HS codes 8471 (laptops) et 8517 (smartphones) figurent dans la liste annexée 2026-04]

## Comptes en devises — instruments disponibles

Voir détail dans `compte-devises.md`. En bref :

| Type de compte | Public | Convertibilité |
|---|---|---|
| Compte PPR Devises (Personne Physique Résidente) | Tous résidents | Libre depuis dérégulation 2025 |
| Compte Professionnel Devises | SUARL/SARL exportatrices | Selon réglementation BCT |
| Compte Convertible Dinar | Résidents avec source devise | Convertible vers étranger sous conditions |

Référence pratique BNA : http://www.bna.tn/fr/compte-personne-physique-residente-en-devises-ou-en-dinars-convertibles.755.html

## Réception paiement freelance plateforme (Upwork / Stripe / Deel / Payoneer)

### Workflow recommandé post-dérégulation 2025

1. **Source** : plateforme étrangère (Upwork, etc.) verse en USD/EUR
2. **Intermédiaire** : Payoneer / Wise / virement SWIFT direct
3. **Compte récepteur tunisien** :
   - **Idéal** : Compte PPR Devises ouvert chez une banque tunisienne (BNA, BIAT, ATTIJARI, ATB, etc.)
   - **Acceptable** : compte dinar standard (banque convertit auto au taux du jour)
4. **Conservation devises** : autorisée sans conversion forcée depuis déc 2025
5. **Conversion vers TND** : à la demande du titulaire, au taux du jour
6. **Déclaration fiscale** : revenus à intégrer dans IRPP / IS selon statut

### Documents à conserver (audit BCT/Fisc)

- Contrat / bon de commande client étranger
- Facture émise (avec mention export TVA 0% si SUARL)
- Justificatif paiement plateforme (relevé Upwork/Stripe/etc.)
- Avis de crédit bancaire en devise
- Relevé de conversion (si conversion en TND)

## Cash devises — entrée/sortie territoire

- **Seuil déclaration** : > **25 000 TND** équivalent en cash devises → déclaration douane obligatoire à l'entrée ET sortie. [src: tn.usembassy.gov]
- Sous le seuil : pas de déclaration cash (mais comptes bancaires restent traçables).
- Non-déclaration = saisie + amende.

## Mythes à débunker

| Mythe | Réalité |
|---|---|
| "Au-delà de 1 000 TND BCT bloque" | **FAUX** — aucune source officielle BCT ne confirme ce seuil. Légende urbaine. |
| "Il faut convertir immédiatement les devises reçues" | **OBSOLÈTE** depuis déc 2025 — conservation autorisée |
| "Upwork est interdit en Tunisie" | **FAUX** — Upwork est utilisable, payment via Payoneer ou virement SWIFT |
| "Patente ne peut pas recevoir de devises" | Historiquement difficile, **assoupli post-déc 2025** |
| "La BCT gèle automatiquement les comptes étrangers >5000 USD" | **FAUX** — pas de gel automatique, vérification possible mais pas systématique |

## Sources

- `data/sources.json` → `bct-cir-2025-13`, `bct-cir-2025-10`, `bct-cir-2025-03`, `bct-cir-2026-04`, `tunisia-forex-deregulation-dec-2025`, `forex-cash-25k`
- `data/bct_circulars.json` → schéma structuré
- `compte-devises.md` (volet pratique)

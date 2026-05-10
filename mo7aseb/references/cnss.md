# CNSS — Caisse Nationale de Sécurité Sociale (régime indépendant)

## Cadre légal

Régime des travailleurs non-salariés. Affiliation à la CNSS obligatoire pour tout exerçant une activité indépendante : patente, gérant majoritaire SUARL, etc. [src: cnss.tn/fr/web/non-salarie/]

## Taux et assiette

- **Taux unique : 14,71 %** (couvre vieillesse, invalidité, décès, soins de base) [src: cleiss.fr/docs/cotisations/tunisie.html]
- **Assiette** : SMIG-48h × coefficient de la classe choisie × 2 (= base mensuelle)
- **SMIG-48h base CNSS 2025** : **508 DT/mois** [src: cnss.tn — needs reverification, voir `data/cnss_classes.json`]

### Formule de calcul cotisation trimestrielle

```
cotisation_trim = SMIG_48h × coefficient_classe × 2 × 14.71% × 3 mois
```

Exemple Classe 1 : 508 × 1 × 2 × 0.1471 × 3 ≈ **448 DT/trimestre**

## Les 10 classes (assiette mensuelle, cotisation trimestrielle indicative)

| Classe | Coeff | Assiette mens. (DT) | Cotisation trim. (DT) |
|---|---|---|---|
| 1 | 1,0 | 508 | 448 |
| 2 | 1,5 | 762 | 673 |
| 3 | 2,0 | 1 016 | 897 |
| 4 | 3,0 | 1 524 | 1 345 |
| 5 | 4,0 | 2 032 | 1 793 |
| 6 | 5,0 | 2 540 | 2 241 |
| 7 | 7,0 | 3 556 | 3 138 |
| 8 | 10,0 | 5 080 | 4 482 |
| 9 | 14,0 | 7 112 | 6 275 |
| 10 | 18,0 | 9 144 | 8 068 |

[src: cnss_classes.json — coefficients 2-9 inférés du pattern, classes 1 et 10 ancrées sources. REQUIRES MANUAL LEGAL VERIFICATION par recoupement direct cnss.tn]

## Choix de la classe — règle pratique

- Le travailleur indépendant **choisit sa classe** lors de l'affiliation initiale.
- Choix généralement guidé par les revenus déclarés au fisc + projection de retraite souhaitée.
- **Classe 1 (minimum légal)** : couverture minimale, retraite faible → choix par défaut des freelancers à faibles revenus.
- **Classes 7+** : recommandées si revenus > 50k DT/an et volonté de constituer une vraie retraite.

> **Réalité terrain** : la majorité des freelancers déclarent en Classe 1 quel que soit leur CA réel, exposition au redressement CNSS quasi-nulle historiquement mais croissante depuis 2024.

## Procédure d'affiliation

1. Se présenter au bureau CNSS du gouvernorat de résidence
2. Remplir formulaire d'affiliation travailleur non-salarié
3. Fournir :
   - CIN
   - Attestation d'inscription RNE (patente ou société)
   - Choix de classe (peut être modifié ultérieurement avec procédure)
4. Recevoir matricule CNSS
5. Première cotisation trimestrielle exigible dès le trimestre suivant

## Conflit CIVP / Karama

[src: cnss_classes.json — civp_conflict]

- Les programmes d'insertion jeunes diplômés (**CIVP**, **Karama**, **AVIE**) exigent typiquement une **attestation de NON-affiliation CNSS**.
- L'affiliation CNSS indépendant FERME l'accès à ces dispositifs.
- **Catch-22 classique** : pour formaliser son activité, on perd l'accès aux subventions à l'embauche.

[REQUIRES MANUAL LEGAL VERIFICATION: confirmer que la règle d'exclusion CIVP/Karama est toujours en vigueur dans son intégralité 2026 — la loi a pu évoluer]

## Régularisation et pénalités

- Cotisations payées en retard : majorations de retard (% mensuel)
- Non-affiliation détectée : régularisation rétroactive possible sur 4 ans, plus pénalités
- Saisie sur compte bancaire possible via voie administrative

## Optimisation légale

1. **Affiliation tardive maîtrisée** : tant qu'aucune activité formelle déclarée RNE/fisc, pas d'obligation CNSS — fenêtre informelle limitée à la phase pré-formalisation.
2. **Classe optimale pour retraite vs coût** : simulation via calculateur secu.tn/fr/calculateur-retraite-non-salaries.html
3. **Cumul activité salariée + indépendant** : double cotisation possible mais une seule retraite finale calculée sur la base la plus avantageuse.

## Sources

- `data/sources.json` → `cnss-non-salaries`, `cleiss-tunisie-cotisations`, `smig-2025`
- `data/cnss_classes.json` → table complète + civp_conflict

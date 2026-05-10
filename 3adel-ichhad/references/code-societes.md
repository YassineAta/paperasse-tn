# Code des Sociétés Commerciales (CSC) — articles clés pour SUARL/SARL

## Cadre légal

Le **Code des Sociétés Commerciales** est régi par la **Loi n°2000-93 du 3 novembre 2000**, modifiée plusieurs fois. Source intégrale : https://www.jurisitetunisie.com/tunisie/codes/csc/Menu.htm

[REQUIRES MANUAL LEGAL VERIFICATION: lister tous les amendements postérieurs à 2020, certains très récents — chercher dans JORT 2023-2026]

## Structure du CSC pertinente pour freelance

| Livre | Contenu | Articles indicatifs |
|---|---|---|
| Livre I | Dispositions générales | art. 1 - 19 |
| Livre II | Sociétés à responsabilité limitée (SARL, SUARL) | art. 90 - 159 |
| Livre III | Sociétés anonymes (SA) | art. 160 - 388 |
| Livre IV | Sociétés en commandite | art. 389+ |
| Livre V | Sociétés de personnes | art. 397+ |

> Pour le freelance qui se constitue : Livre II est l'essentiel. Voir surtout articles **90-159**.

## Articles clés SUARL / SARL

[REQUIRES MANUAL LEGAL VERIFICATION: contenu exact de chaque article — confirmer libellé via texte officiel]

### Art. 90-95 : dispositions générales SARL

- Forme commerciale, nombre d'associés (2-50 pour SARL)
- Responsabilité limitée aux apports
- Capital minimum [REQUIRES VERIFICATION: 1 000 DT confirmer]

### Art. 96-100 : constitution

- Statuts écrits obligatoires
- Mentions obligatoires dans les statuts (raison sociale, siège, objet, capital, durée, etc.)
- Publication au JORT

### Art. 101-115 : apports et capital

- Apports en numéraire et en nature
- Évaluation des apports en nature
- Capital social, parts sociales, libération

### Art. 116-127 : gestion

- Désignation et révocation des gérants
- Pouvoirs et limites
- Responsabilité civile et pénale des gérants

### Art. 128-138 : décisions des associés

- Assemblées générales ordinaires (AGO) et extraordinaires (AGE)
- Majorités requises
- Procès-verbaux et registres

### Art. 139-148 : contrôle, comptes annuels

- Tenue de comptabilité
- Approbation des comptes
- Dépôt au RNE

### Art. 148-159 : SUARL spécifiquement

- Art. 148 : définition SUARL (associé unique)
- Art. 149-154 : règles propres à l'associé unique
- Art. 155-159 : transformation SUARL ↔ SARL

## Différences SUARL vs SARL — synthèse pratique

| Critère | SUARL | SARL |
|---|---|---|
| Nombre d'associés | 1 | 2 - 50 |
| Capital minimum | 1 000 DT | 1 000 DT |
| Statuts | Simplifiés | Plus complexes (relations associés) |
| Décisions | Par l'associé unique (PV consigné dans registre) | AGO/AGE selon majorités CSC |
| Cessions de parts | Pas applicable (associé unique) | Conditions de cession dans statuts + agrément |
| Transformation | SUARL → SARL automatique si entrée d'un 2e associé | Bascule SA possible si dépassement seuils |
| Responsabilité gérant | Articles 116-127 et règles spécifiques | Idem |

## Régimes de société choisis selon profil

### Freelance dev seul, CA < 100k DT/an
→ **SUARL** typiquement, sauf si on reste en patente forfaitaire

### Studio dev 2-5 personnes, projets partagés
→ **SARL** (permet répartition des parts entre associés)

### Levée de fonds prévue / actionnariat large
→ **SA** (mais complexité ↑↑, audit comptes obligatoire)

### Activité avec risque illimité indispensable (rare)
→ Société en nom collectif (déconseillé pour tech freelance)

## Sociétés totalement exportatrices — régime d'avantage

[src: tunisieindustrie.nat.tn — Code Incitations Investissement Loi 2016-71]

Une SUARL/SARL qui réalise **plus de 70%** de son CA en export bénéficie de :
- **IS 0%** pendant période d'incitation (durée à reconfirmer LF 2026)
- **TVA suspendue** sur achats locaux et imports équipement
- **Avantages CNSS** spécifiques (taux préférentiels possibles)
- **Régime douanier privilégié** (admission temporaire, etc.)

[REQUIRES MANUAL LEGAL VERIFICATION: seuil 70% + durée période incitation 2026 — vérifier modifications LF 2026 sur Code Investissement]

## Articles à citer pour clauses standard SUARL

Pour un statuts SUARL minimal, les clauses doivent renvoyer (entre autres) à :
- Art. 90-91 (forme et responsabilité)
- Art. 96 (mentions obligatoires)
- Art. 148-149 (associé unique)
- Art. 116-118 (gérance)
- Art. 139 (comptes annuels)

Voir le modèle dans `statuts-suarl-clauses.md`.

## Sources

- `data/sources.json` → `code-societes-commerciales`, `code-incitations-investissement`
- `rne.md` (procédure d'inscription)
- `statuts-suarl-clauses.md` (template)

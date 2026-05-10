# SUARL — Société Unipersonnelle À Responsabilité Limitée

## Définition

Société commerciale à associé unique, à responsabilité limitée au capital social. Cadre juridique : **Code des Sociétés Commerciales (Loi 2000-93 modifiée)** — articles 148 et suivants. [src: jurisitetunisie.com/tunisie/codes/csc]

## Caractéristiques clés

- **Patrimoine séparé** — la responsabilité de l'associé est LIMITÉE au capital social apporté. C'est l'argument #1 de migration depuis patente.
- **Capital social minimum** : 1 000 DT (libéré au moins partiellement à la constitution). [REQUIRES MANUAL LEGAL VERIFICATION: confirmer 1000 DT n'a pas été révisé par LF récente]
- **Imposition à l'IS** (Impôt sur les Sociétés) :
  - Taux **25%** par défaut
  - **20%** si CA < 500 000 DT [src: data/irpp_brackets.json + chaexpert.com/tunisie-loi-de-finances-2026]
  - **10%** agriculture/pêche/artisanat
  - **0%** pendant période d'incitation export (puis 10%) — voir code-societes.md

## Pièces à fournir pour création SUARL

[src: proservy.com/creation-dentreprise/suarl + RNE]

1. **Statuts** rédigés en français (3 exemplaires minimum, voir `3adel-ichhad/references/statuts-suarl-clauses.md`)
2. **CIN** de l'associé unique (copie conforme)
3. **Justificatif domiciliation siège social** :
   - Bail commercial OU
   - Domiciliation auprès d'une société agréée OU
   - Acte de propriété
4. **Attestation de blocage du capital** délivrée par une banque tunisienne
5. **Déclaration d'existence** auprès du BCI (Bureau de Contrôle des Impôts)
6. **Inscription au RNE**
7. **Publication au JORT** (insertion légale, env. 200-300 DT)
8. **Affiliation CNSS** du gérant
9. **Domiciliation fiscale** + obtention matricule fiscal

## Coût total approximatif de création

| Poste | Montant DT | Statut |
|---|---|---|
| Capital social minimum | 1 000 | verified |
| Frais RNE | 100-200 | partial |
| Publication JORT | 200-300 | partial |
| Honoraires expert-comptable / notaire constitution | 500-1 500 | indicative |
| Timbres fiscaux divers | 30-100 | partial |
| **Total démarrage hors capital** | **~800-2 100 DT** | indicative |

[REQUIRES MANUAL LEGAL VERIFICATION: chiffres frais RNE / JORT à jour 2026]

## Obligations comptables et déclaratives

- **Comptabilité de droit commun** : journaux légaux, grand livre, balance, états financiers annuels.
- **Tenue obligatoire** par expert-comptable OU dirigeant compétent (au-dessus de certains seuils, expert-comptable agréé OEC obligatoire).
- **Dépôt états financiers au RNE** : dans les 6 mois de clôture (typiquement avant fin juin pour exercice civil).
- **Déclarations fiscales** :
  - Mensuelles : retenues à la source (RAS), TVA si assujettie
  - Trimestrielles : acomptes provisionnels IS (3 acomptes)
  - Annuelles : déclaration d'employeur (DAS), liasse fiscale
- **Déclaration CNSS** trimestrielle (gérant + salariés éventuels)

## TVA

- **Régime réel** automatique si SUARL — donc TVA appliquée.
- Taux standard : **19%**.
- Taux réduit : **13%**, **7%**, voire **0%** (export de services) — voir `tva-tn.md`.
- Possibilité régime de **TVA suspensive** pour les sociétés totalement exportatrices (CTII Loi 2016-71).

## Avantages export pour SUARL totalement exportatrice

[src: code-incitations-investissement → tunisieindustrie.nat.tn]

- IS à 0% pendant période d'incitation (durée à reconfirmer LF 2026)
- TVA suspendue à l'import d'équipement
- Réception devises facilitée
- CNSS éligible aux régimes d'avantages

[REQUIRES MANUAL LEGAL VERIFICATION: durée précise période d'incitation 2026 + statut "totalement exportatrice" plancher CA export]

## Différence SUARL vs SARL

| Critère | SUARL | SARL |
|---|---|---|
| Nombre d'associés | 1 | 2 à 50 |
| Capital minimum | 1 000 DT | 1 000 DT |
| Gestion | Gérant unique (souvent l'associé) | Gérant ou cogérance |
| Conversion | Devient SARL si entrée d'un 2e associé | Reste SARL |
| Statuts | Plus simples (pas de relations associés) | Clauses sur cessions, majorités, etc. |

## Quand migrer patente → SUARL ?

Triggers concrets :
1. **CA dépasse 50k DT** (services) ou s'approche de 100k DT (commercial) → seuil régime forfaitaire
2. **Contrat B2B exigeant personne morale** (marché public, grande entreprise, plateforme étrangère)
3. **Risque litige client** matérialisé (clause de pénalité, contentieux)
4. **Embauche prévue** au-delà de 1-2 salariés
5. **Levée de fonds / partenaire** envisagée
6. **Accès facilités Code Investissement** souhaité

## Sources

- `data/sources.json` → `code-societes-commerciales`, `proservy-suarl`, `code-incitations-investissement`
- `data/irpp_brackets.json` → `is_rates`
- `3adel-ichhad/references/statuts-suarl-clauses.md` → modèle statuts

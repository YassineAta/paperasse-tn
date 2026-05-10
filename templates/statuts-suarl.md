# Template — Statuts SUARL (version courte, génération rapide)

> ⚠️ **Format-canon** : ce template est à **imprimer en 3 exemplaires papier originaux**, signés à la main, par l'associé unique. **Pas de signature électronique** acceptée au RNE pour statuts (sauf si ANCE explicitement reconnue par votre antenne RNE — à vérifier localement).
>
> Pour la version complète avec toutes les clauses et annexes, voir `3adel-ichhad/references/statuts-suarl-clauses.md`.

## Variables à compléter

```
{NOM_SOCIETE}       : ATLAS DEV TUNIS
{CAPITAL_DT}        : 1000
{CAPITAL_LETTRES}   : MILLE
{NB_PARTS}          : 100
{VALEUR_PART}       : 10
{ASSOCIE_NOM}       : Mohamed Ali Ben Salem
{ASSOCIE_CIN}       : 12345678
{ASSOCIE_ADRESSE}   : 12 rue de la Liberté, Tunis
{ASSOCIE_NATIONALITE}: Tunisienne
{ADRESSE_SIEGE}     : 12 rue de la Liberté, Tunis
{GOUVERNORAT}       : Tunis
{OBJET_SOCIAL}      : [voir Article 3 ci-dessous]
{DUREE_ANNEES}      : 99
{DATE_CONSTITUTION} : 15/05/2026
```

---

## STATUTS — {NOM_SOCIETE} SUARL

**Soussigné** : Monsieur/Madame {ASSOCIE_NOM}, CIN n° {ASSOCIE_CIN}, demeurant à {ASSOCIE_ADRESSE}, nationalité {ASSOCIE_NATIONALITE}, a établi les statuts ci-après d'une Société Unipersonnelle à Responsabilité Limitée.

---

### Article 1 — Forme

SUARL régie par les articles 148 et suivants du Code des Sociétés Commerciales tunisien (Loi n°2000-93 modifiée).

### Article 2 — Dénomination

« **{NOM_SOCIETE}** » — précédée ou suivie partout de « Société Unipersonnelle à Responsabilité Limitée » ou « SUARL », avec énonciation du capital social.

### Article 3 — Objet

La société a pour objet, tant en Tunisie qu'à l'étranger :

{OBJET_SOCIAL}

*Exemple typique pour dev freelance : « Le développement, la conception, la maintenance et la commercialisation de logiciels et solutions informatiques ; le conseil et la prestation de services dans le domaine des technologies de l'information ; la formation associée ; et plus généralement toute opération industrielle, commerciale ou financière, mobilière ou immobilière, se rattachant directement ou indirectement à l'objet social. »*

[REQUIRES NOTAIRE SIGNATURE — vérifier si activité réglementée éventuelle]

### Article 4 — Siège social

{ADRESSE_SIEGE}, gouvernorat de {GOUVERNORAT}, Tunisie. Transférable par décision de l'associé unique.

### Article 5 — Durée

{DUREE_ANNEES} années à compter de l'immatriculation au RNE.

### Article 6 — Apports

Apport en numéraire de **{CAPITAL_DT} dinars tunisiens ({CAPITAL_LETTRES} dinars)** intégralement libéré, déposé chez la banque [NOM_BANQUE], attestation de blocage annexée.

### Article 7 — Capital social

Capital fixé à **{CAPITAL_DT} dinars**, divisé en **{NB_PARTS} parts sociales** de **{VALEUR_PART} dinars** chacune.

### Article 8 — Gérance

La société est gérée par **{ASSOCIE_NOM}** (associé unique), pour une durée indéterminée. Pouvoirs étendus dans la limite de l'objet social et des dispositions des articles 116 à 127 du CSC.

### Article 9 — Décisions de l'associé unique

L'associé unique exerce les pouvoirs dévolus à l'assemblée des associés par le CSC. Décisions consignées dans un registre tenu au siège.

### Article 10 — Exercice social

Du 1er janvier au 31 décembre. Premier exercice : date d'immatriculation → 31 décembre {ANNEE_PREMIER_EXERCICE}.

### Article 11 — Comptes et résultats

Inventaire, comptes annuels et rapport de gestion à la clôture de chaque exercice. Réserve légale 5% du bénéfice annuel jusqu'à 10% du capital. Bénéfice attribué à l'associé unique selon décision.

### Article 12 — Dissolution

Dans les cas prévus par la loi. Liquidation selon CSC.

### Article 13 — Juridiction

Litiges relevant des tribunaux compétents de {GOUVERNORAT}.

---

**Fait à {GOUVERNORAT}, le {DATE_CONSTITUTION}, en trois exemplaires originaux.**

L'associé unique :

{ASSOCIE_NOM}


_______________________________
(signature manuscrite)

---

## [REQUIRES NOTAIRE SIGNATURE]

> Le présent modèle est un **point de départ**. Avant signature :
> 1. Faire relire par un notaire ou avocat agréé
> 2. Adapter l'Article 3 (objet social) précisément à votre activité
> 3. Vérifier si une activité réglementée nécessite un agrément préalable
> 4. Imprimer en **3 exemplaires originaux** sur papier
> 5. Signer à la main (encre, pas scan) chaque exemplaire
> 6. Joindre l'attestation de blocage du capital de la banque

## Annexes à joindre au dossier RNE

1. Attestation de blocage du capital (banque)
2. Contrat de bail ou domiciliation du siège
3. CIN copie conforme
4. Formulaire d'immatriculation RNE
5. Quittance des timbres et frais
6. Récépissé déclaration d'existence au BCI (matricule fiscal)

## Checklist anti-friction clerk RNE

- [ ] Dénomination vérifiée disponible (attestation non-similarité RNE)
- [ ] Capital identique partout (statuts ↔ attestation banque)
- [ ] Adresse siège identique partout (orthographe)
- [ ] CIN reproduite à l'identique
- [ ] Objet social sans activité réglementée non agréée
- [ ] 3 exemplaires papier signés à la main (encre, pas scan)
- [ ] Pages numérotées
- [ ] Date de constitution = date de signature

## Référence

- `3adel-ichhad/references/statuts-suarl-clauses.md` — version complète avec toutes clauses
- `3adel-ichhad/references/code-societes.md` — articles CSC référencés
- `3adel-ichhad/references/rne.md` — procédure inscription
- `data/output_formats.json` → `inscription_rne`

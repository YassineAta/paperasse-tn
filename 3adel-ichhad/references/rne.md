# RNE — Registre National des Entreprises (Tunisie)

## Présentation

Le **RNE** (Registre National des Entreprises) est le registre officiel tunisien centralisant l'immatriculation des entreprises, créé par la **Loi 2018-52** unifiant les anciens registres du commerce. Toute entreprise — patente, SUARL, SARL — doit être inscrite.

[REQUIRES MANUAL LEGAL VERIFICATION: numéro exact loi RNE 2018-52 + amendements ultérieurs — à confirmer dans JORT]

URLs : 
- registre-entreprises.tn (portail public)
- rne.tn (variante observée)

[REQUIRES MANUAL LEGAL VERIFICATION: confirmer URL canonique RNE en vigueur 2026]

## Inscriptions au RNE — types

| Type | Statut juridique sous-jacent | Délai indicatif |
|---|---|---|
| Personne physique commerçante | Patente | 1-3 jours |
| SUARL | Société commerciale unipersonnelle | 5-15 jours |
| SARL | Société commerciale pluripersonnelle | 7-21 jours |
| SA / SCA / autres | Selon statut | Variable |

## Pièces à fournir pour SUARL

[src: proservy.com/creation-dentreprise/suarl + RNE — à confirmer liste à jour 2026]

1. **Statuts de la société** rédigés en français — 3 exemplaires originaux signés (modèle dans `statuts-suarl-clauses.md`)
2. **Déclaration d'investissement** (si applicable, formulaire API)
3. **Attestation de blocage du capital** délivrée par la banque tunisienne dépositaire
4. **CIN** de l'associé unique (copie certifiée conforme)
5. **Justificatif domiciliation siège social** :
   - Contrat de bail commercial, OU
   - Acte de propriété, OU
   - Contrat de domiciliation auprès d'une société agréée
6. **Quittance des frais de constitution** (timbre fiscal + frais RNE)
7. **Formulaire d'immatriculation RNE** dûment rempli (Cerfa équivalent)
8. **Déclaration d'existence** auprès du BCI (Bureau de Contrôle des Impôts) compétent
9. **Publication au JORT** d'un avis de constitution (insertion légale)

## Pièces à fournir pour Patente (personne physique)

1. **CIN** copie conforme
2. **Justificatif domiciliation** activité (bail / propriété / domiciliation)
3. **Formulaire d'inscription RNE personne physique**
4. **Déclaration d'existence** auprès du BCI compétent
5. **Carte d'identification fiscale** (matricule fiscal délivré au moment de la déclaration d'existence)
6. **Autorisation spécifique** si activité réglementée (ex: médical, juridique, sécurité)

## Coûts indicatifs

[REQUIRES MANUAL LEGAL VERIFICATION: tarifs RNE 2026]

| Poste | Patente (DT) | SUARL (DT) |
|---|---|---|
| Inscription RNE | 70-150 | 100-200 |
| Timbre fiscal déclaration | 30 | 30-50 |
| Publication JORT | 0 | 200-300 |
| Frais notaire / expert-comptable (si externalisé) | 0-200 | 500-1 500 |
| **Total approximatif** | **~100-380** | **~830-2 050** |

## Sources de friction au clerk RNE — préventions

[Compte rendu Phase 2 OSINT — anxiétés freelancers]

### Friction #1 — Domiciliation insuffisamment justifiée
- **Cause** : bail informel, attestation sur l'honneur, adresse résidentielle non distinctement séparée
- **Prévention** : bail commercial enregistré chez la recette des finances OU contrat de domiciliation avec société agréée

### Friction #2 — Statuts non conformes
- **Cause** : clauses ambiguës, capital non clairement libéré, objet social trop vague ou hors nomenclature
- **Prévention** : utiliser modèle de `statuts-suarl-clauses.md` qui suit les exigences canoniques du CSC

### Friction #3 — Matricule fiscal en attente
- **Cause** : la déclaration d'existence au BCI doit précéder ou être en cours pour finaliser RNE
- **Prévention** : déposer la déclaration d'existence en parallèle de la procédure RNE — généralement 1-3 jours pour matricule

### Friction #4 — Capital non libéré conforme
- **Cause** : capital "libéré 1/3" mal documenté, attestation banque sans mention exacte
- **Prévention** : exiger de la banque une **attestation de blocage** mentionnant montant exact, devise, et clause "à libérer dès immatriculation RNE"

### Friction #5 — Activité réglementée non vérifiée
- **Cause** : objet social inclut implicitement une activité nécessitant agrément (ex: prestations IT pour secteur médical)
- **Prévention** : rédiger objet social précis et écarter explicitement les activités réglementées si non agréé

## Procédure pratique étape par étape (SUARL)

```
J-7   : Choisir un cabinet / expert-comptable / notaire (ou DIY) + nom de société
J-5   : Réserver le nom auprès du RNE (attestation de non-similarité)
J-3   : Rédiger statuts + ouvrir compte bancaire + déposer capital
J0    : Déposer dossier complet au RNE (en ligne ou physique)
        Déposer déclaration d'existence au BCI
J+3   : Recevoir matricule fiscal
J+5-15: Recevoir extrait RNE (Kbis tunisien équivalent)
J+10  : Publication JORT
J+15  : Affiliation CNSS gérant
J+20  : Activation comptes bancaires opérationnels
```

## Référentiel légal

- **Loi 2018-52** : création RNE [REQUIRES VERIFICATION: numéro exact + date promulgation]
- **Décret d'application** : modalités d'inscription [REQUIRES VERIFICATION]
- **Code des Sociétés Commerciales** (Loi 2000-93 modifiée) : articles relatifs à SUARL/SARL → voir `code-societes.md`

## Sources

- `data/sources.json` → `rne-portail`, `proservy-suarl`, `proservy-patente`
- `code-societes.md` (cadre juridique sous-jacent)
- `statuts-suarl-clauses.md` (modèle prêt-à-l'emploi)

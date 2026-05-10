# Template — Guide saisie Déclaration CNSS Trimestrielle (Travailleur Non-Salarié)

> Format-canon : la déclaration CNSS pour indépendants se fait par **saisie en ligne sur l'espace assuré CNSS**, pas par dépôt d'un fichier. Ce template est un **guide de saisie** + brouillon, pas un document à uploader.
>
> Source canal : portail CNSS (à confirmer URL exact pour espace non-salarié 2026).

---

## Étape 1 — Préparer les valeurs

Avant connexion au portail CNSS, rassembler :

| Champ | Valeur |
|---|---|
| Matricule CNSS | {MATRICULE_CNSS} |
| Trimestre concerné | {TRIMESTRE}  (T1 / T2 / T3 / T4) |
| Année | {ANNEE} |
| Classe choisie | {CLASSE_NUM}  (1 à 10) |
| Coefficient classe | {COEFFICIENT}  (1.0 / 1.5 / 2.0 / 3.0 / 4.0 / 5.0 / 7.0 / 10.0 / 14.0 / 18.0) |
| SMIG-48h base | 508 DT/mois (à confirmer Q2 2026) |
| Assiette mensuelle | {ASSIETTE} = SMIG × coeff × 2 |
| Taux | 14,71 % |
| **Cotisation trimestrielle** | {COTISATION} = Assiette × 14,71% × 3 |

### Formule de vérification

```
cotisation = SMIG_48h × coefficient × 2 × 0.1471 × 3
```

### Exemple Classe 1

```
cotisation = 508 × 1.0 × 2 × 0.1471 × 3
           = 508 × 2 × 0.4413
           ≈ 448 DT par trimestre
```

---

## Étape 2 — Connexion au portail CNSS

1. Aller sur **cnss.tn** → espace assuré non-salarié (URL exact à reconfirmer 2026)
2. Authentification (matricule CNSS + mot de passe ou e-CIN)
3. Section "Déclaration trimestrielle / paiement"

---

## Étape 3 — Saisie

1. Sélectionner le **trimestre** et **année** concernés
2. Vérifier la **classe** active (si vous voulez changer, c'est une procédure séparée)
3. Le portail calcule **automatiquement** le montant attendu — comparer à votre brouillon ci-dessus
4. Choisir le **mode de paiement** :
   - Carte bancaire
   - Virement bancaire (avec RIB CNSS fourni)
   - Espèces en bureau CNSS (déconseillé — perte de temps)
5. Valider et imprimer le **récépissé de déclaration** + **reçu de paiement**

---

## Étape 4 — Archivage

Conserver pour 10 ans :
- Récépissé de déclaration trimestrielle
- Reçu de paiement
- Capture d'écran de la confirmation

---

## Cas particuliers

### Première déclaration après affiliation

- Premier trimestre démarre le trimestre suivant l'affiliation
- Si affiliation 15 mars : première cotisation T2 (avril-juin)

### Changement de classe

- Procédure séparée (formulaire dédié) — peut prendre 1-2 trimestres avant effet
- Justifier le changement par : variation de revenus, projection retraite, etc.

### Retard de paiement

- Majoration mensuelle (taux à confirmer 2026)
- Risque de saisie sur compte bancaire après mise en demeure
- Régularisation possible mais avec pénalités

### Cumul activité salariée + indépendant

- Double cotisation (CNSS salariée par employeur + CNSS indépendant)
- Une seule retraite finale calculée sur la base la plus avantageuse
- Vérifier que le matricule CNSS est unique (pas de double matricule)

---

## Référence

- `mo7aseb/references/cnss.md`
- `data/cnss_classes.json` → table des 10 classes
- `data/output_formats.json` → `declaration_cnss_trimestrielle`

## Sources

- swiver.io/blog/declaration-trimestrielle-cnss/
- cnss.tn/fr/web/non-salarie/

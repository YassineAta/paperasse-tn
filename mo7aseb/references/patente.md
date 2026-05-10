# Patente — Entreprise Individuelle (Personne Physique)

## Définition

La "patente" en Tunisie = exercice d'une activité commerciale, industrielle, artisanale ou de services en **personne physique**, sans création d'entité juridique distincte. C'est le statut le plus simple et le plus rapide à obtenir. [src: proservy.com/creation-dentreprise/entreprise-individuelle-personne-physique-patente-tunisie]

## Caractéristiques clés

- **Pas de patrimoine séparé** — Le patrimoine personnel du contribuable RÉPOND DES DETTES de l'activité. C'est l'angoisse #1 des freelancers tunisiens. [src: emotional_anchor confirmed Phase 2 OSINT]
- **Imposition à l'IRPP** — pas à l'IS. Le bénéfice de la patente est ajouté aux autres revenus du foyer.
- **Régime d'imposition au choix** :
  - **Régime Forfaitaire** si CA ≤ 100k DT (commercial/artisanal) ou ≤ 50k DT (services). [src: swiver.io/blog/regime-forfaitaire-tunisie]
  - **Régime Réel** obligatoire au-delà.

## Pièces à fournir (registre commerce / RNE)

[REQUIRES MANUAL LEGAL VERIFICATION: liste exacte 2026 — varie selon activité]

Typiquement :
- CIN copie certifiée conforme
- Contrat de bail ou titre de propriété du local
- Déclaration d'existence auprès du Bureau de Contrôle des Impôts (BCI) compétent
- Inscription au RNE (Registre National des Entreprises) [src: registre-entreprises.tn]
- Attestation municipale (si activité soumise à autorisation)

## Coûts approximatifs de démarrage

| Poste | Montant DT | Statut |
|---|---|---|
| Inscription RNE patente | ~70-150 | [REQUIRES MANUAL LEGAL VERIFICATION] |
| Timbre fiscal déclaration existence | 30 | partiel |
| Déclaration existence en retard | 1 000 - 50 000 (pénalité) | verified [src: irpp_brackets.json] |
| Patente municipale annuelle | variable selon commune | unverified |

## Régimes d'imposition disponibles

### Régime Forfaitaire (par défaut, si éligible)

- **CA ≤ 10 000 DT** : forfait fixe 100 DT/an (rural) ou 200 DT/an (urbain). [src: swiver.io]
- **CA 10 000 – 100 000 DT** (commercial/artisanal) ou **≤ 50 000 DT** (services) : 3% du CA, libératoire de l'IRPP. [src: jibaya.tn — Note Commune N°27]
- **LF 2026** : nouveaux montants forfaitaires 4 000 – 5 000 DT/an selon activité, -50% en zone rurale. [src: businessnews.com.tn/2025/12/16]

### Régime Réel

Obligatoire si CA dépasse les plafonds, ou option volontaire. Comptabilité complète exigée, IRPP au barème progressif. Voir `irpp.md`.

## Limitations critiques

1. **Pas accès marchés publics gros calibre** — beaucoup de cahiers de charges exigent SARL/SUARL.
2. **Pas de facture export TVA 0%** clean sans formalités supplémentaires (vérifier au cas par cas).
3. **Difficulté ouverture compte devises** freelance — historiquement compliquée pour patente, MAIS dérégulation déc 2025 a assoupli. [src: bct_circulars.json — forex_deregulation_2025]
4. **CIVP/Karama incompatibilité** — affiliation CNSS indépendant ferme l'accès. [src: cnss_classes.json — civp_conflict]

## Décision patente vs SUARL — règle de pouce

| Critère | Patente | SUARL |
|---|---|---|
| CA prévu < 50k DT services | ✅ | ⚠️ overkill |
| Risque litige client B2B élevé | ❌ patrimoine exposé | ✅ |
| Vente à des grandes entreprises / marchés publics | ❌ souvent refusé | ✅ |
| Compte devises freelance simple | ⚠️ historique difficile, OK post-déc-2025 | ✅ |
| Coût annuel comptabilité | 0 à 1 000 DT (forfaitaire) | 1 200 - 3 000 DT (réel) |
| Délai création | 1-3 jours | 7-21 jours |

> **Règle pratique pour dev freelance TN 2026** : patente forfaitaire si CA prévisionnel ≤ 50k DT/an et clients individuels ; SUARL dès clients B2B sérieux ou CA > 50k DT.

## Sources

- `data/sources.json` → entries: `proservy-patente`, `regime-forfaitaire-conditions`, `lf-2026-forfaitaire-reform`
- `data/irpp_brackets.json` → section `regime_forfaitaire`

# Régime Forfaitaire — éligibilité, calcul, basculement

## Qui est éligible ?

[src: jibaya.tn — Note Commune N°27 + swiver.io/blog/regime-forfaitaire-tunisie]

- **Personnes physiques** exerçant une activité commerciale, industrielle, artisanale ou de services.
- **Plafond CA** :
  - **100 000 DT/an** : commercial, industriel, artisanal
  - **50 000 DT/an** : services (dev, conseil, professions libérales non réglementées)
- **Non éligibles** :
  - Sociétés (SUARL, SARL, etc.) → IS obligatoire
  - Professions réglementées (avocats, médecins, experts-comptables) → barème spécifique
  - Importateurs / exportateurs systématiques
  - Activités exclues par la liste (à vérifier annuellement)

> ⚠️ Plafonds **inchangés depuis 2012** — non révisés à l'inflation. La LF 2026 introduit une réforme paramétrique (forfaits fixes 4-5k DT) mais ne relève pas les plafonds. [src: lapresse.tn/2025/09/14/tribune-quand-la-fiscalite-exclut-au-lieu-dinclure]

## Calcul du forfait — règles avant LF 2026

| CA annuel | Imposition |
|---|---|
| ≤ 10 000 DT | **100 DT/an** (zone rurale, hors municipalité) ou **200 DT/an** (zone urbaine) |
| 10 001 – 100 000 DT (commercial/artisanal) | **3 % du CA** libératoire de l'IRPP |
| 10 001 – 50 000 DT (services) | **3 % du CA** libératoire |

## Réforme LF 2026

[src: businessnews.com.tn/2025/12/16 + sources.json id `lf-2026-forfaitaire-reform`]

- Forfaits **fixes** entre **4 000 et 5 000 DT/an** selon nature d'activité.
- **Réduction de 50%** pour activités en zone rurale.
- Maintien des plafonds de CA pour éligibilité.

[REQUIRES MANUAL LEGAL VERIFICATION: nomenclature exacte des activités et leur tranche forfaitaire LF 2026 — consulter texte loi publié JORT 2025/2026 et Note Commune DGI qui en découle]

## Obligations comptables — régime forfaitaire

Minimales mais existantes :
1. **Registre des recettes** chronologique (papier ou électronique) — facture par facture
2. **Conservation des factures émises** (10 ans)
3. **Déclaration annuelle simplifiée** auprès du BCI
4. **Pas de TVA à collecter** (non assujetti) — mais aussi **pas de TVA à déduire** sur achats

## Avantages / Inconvénients

### Avantages
- Simplicité absolue
- Coût comptable nul ou minimal
- Pas de TVA, pas de retenues, pas d'acomptes
- Pas de bilan, pas de liasse fiscale

### Inconvénients
- **CA plafonné** → bloque la croissance
- **Pas de TVA déductible** → coût des achats pros plus élevé
- **Image professionnelle** : certains clients B2B refusent les factures forfaitaires sans TVA
- **Pas d'option export 0% utilisable** (puisque pas de TVA)
- **Patrimoine personnel exposé** (statut patente)

## Quand basculer vers le réel ?

Triggers :
1. CA approche ou dépasse le plafond → bascule **obligatoire**
2. Clients exigent une facture avec TVA déductible → option **volontaire** vers réel
3. Achats professionnels importants (laptop, logiciels) → la déduction TVA 19% peut justifier le réel
4. Activité d'export servies > 50% du CA → meilleur cadre via SUARL réel (TVA 0% + récupération TVA achats)

### Bascule régime forfaitaire → réel

- **Option** déclarée auprès du BCI avant le 1er avril de l'année d'application
- **Bascule obligatoire** dès dépassement du plafond CA (constatée à l'IRPP N+1)
- Pas de retour arrière facile : option du réel généralement **irrévocable** pendant plusieurs années [REQUIRES MANUAL LEGAL VERIFICATION: durée verrouillage 2026]

## Cas pratique dev freelance — décision

**Profil** : Dev React, CA projeté 40 000 DT/an (services), célibataire, achète 3 000 DT/an d'outils (laptop, JetBrains, Figma).

| Option | Coût annuel total | Risque |
|---|---|---|
| Patente forfaitaire | 3% × 40k = **1 200 DT** | Patrimoine exposé, pas de TVA récupérable sur 3k achats |
| Patente réel | IRPP barème ≈ 8-10k DT + CNSS Classe 1 (1.8k) + comptable (1k) = **~11-13k DT** | Patrimoine exposé, mais TVA déductible 570 DT |
| SUARL réel | IS 20% × ~25k bénéfice = 5k + CNSS gérant + comptable + frais constit (amortis) = **~8-10k DT/an** | Patrimoine protégé, TVA déductible, image pro |

> **Décision optimale** à ce niveau de CA : **patente forfaitaire**, sauf si risque litige élevé ou besoin image B2B forte → alors SUARL malgré le coût.

## Sources

- `data/sources.json` → `regime-forfaitaire-conditions`, `lf-2026-forfaitaire-reform`
- `data/irpp_brackets.json` → section `regime_forfaitaire`
- `patente.md` (statut juridique)
- `irpp.md` (alternative régime réel)

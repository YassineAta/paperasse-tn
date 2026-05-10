# IRPP — Impôt sur le Revenu des Personnes Physiques (TN 2026)

## Barème 2026 (Loi de Finances 2026)

[src: chaexpert.com/tunisie-loi-de-finances-2026 + jibaya.tn Note Commune 3/2025]

| Tranche (DT) | Taux | Cumul max d'impôt (DT) |
|---|---|---|
| 0 – 5 000 | **0 %** | 0 |
| 5 001 – 20 000 | **26 %** | 3 900 |
| 20 001 – 30 000 | **28 %** | 6 700 |
| 30 001 – 50 000 | **32 %** | 13 100 |
| > 50 000 | **35 %** | — |

- **Minimum d'imposition** : 45 DT/an (même si tranche 0%)
- **CSS** (Contribution Sociale de Solidarité) : 1 % par défaut, **0,5 % pour les revenus 2025** (réduction conjoncturelle) — vérifier reconduction LF 2026.

## Déductions standard avant barème

| Déduction | Montant (DT/an) |
|---|---|
| Chef de famille | 150 |
| Par enfant à charge (max 5) | 100 |
| Par parent à charge | 150 |
| Cotisation CNSS salarié (employés) | 9,18 % du brut |
| Cotisation CNSS non-salarié (indépendant) | 14,71 % de l'assiette |

## Calcul IRPP — exemple freelance dev

**Hypothèse** : CA brut 60 000 DT/an, frais professionnels 8 000 DT, régime réel, célibataire sans enfants, CNSS Classe 1 (448 DT/trim × 4 = 1 792 DT/an).

```
Bénéfice net brut       = 60 000 - 8 000 = 52 000 DT
- CNSS déductible       = -1 792 DT
- Chef de famille       = 0 DT (célibataire)
= Revenu imposable      = 50 208 DT

IRPP par tranche :
  0 - 5 000      → 0 %       → 0 DT
  5 001 - 20 000 → 26 %      → 3 900 DT
  20 001 - 30 000 → 28 %     → 2 800 DT
  30 001 - 50 000 → 32 %     → 6 400 DT
  50 001 - 50 208 → 35 %     → 73 DT
                  Total IRPP : 13 173 DT

+ CSS 0.5%      = 251 DT
= Impôt total    = 13 424 DT (soit ~26.7% du revenu imposable)
```

> **Réalité** : le freelance dev sous régime réel paie ~25-30% de son revenu net en IRPP+CSS. Comparé au régime forfaitaire 3% du CA, le réel devient désavantageux dès que le CA monte mais le forfaitaire est plafonné à 50k DT pour services.

## Régime Forfaitaire (rappel — voir patente.md)

| CA (DT) | Imposition |
|---|---|
| ≤ 10 000 | 100 DT/an (rural) ou 200 DT/an (urbain) |
| 10 001 – 100 000 (commercial/artisanal) ou ≤ 50 000 (services) | **3 % du CA** libératoire |
| LF 2026 reforme | Forfaits 4 000 – 5 000 DT/an, -50% rural |

## Acomptes et déclarations

### Personne physique régime réel
- **Déclaration annuelle** : avant 25 avril (BIC) / 25 mai (BNC professions libérales)
- **Acomptes provisionnels** : 3 versements (juin, septembre, décembre) = 30% de l'IRPP N-1 chacun

### Régime forfaitaire
- **Déclaration unique annuelle** simplifiée
- Pas d'acomptes provisionnels

### SUARL (rappel — IS pas IRPP)
- Voir `suarl.md` pour IS et liasse fiscale

## Retenue à la source (RAS) — important freelance

- Honoraires versés à un freelance par une entreprise tunisienne assujettie : **RAS 10 %** (résidents) ou 15% (non-résidents) — verser au fisc dans le mois suivant. [REQUIRES MANUAL LEGAL VERIFICATION: taux exacts 2026]
- Cette RAS est **imputable** sur l'IRPP final → ne pas oublier de la déclarer.

## Sources

- `data/sources.json` → `irpp-bareme-2026`, `note-commune-3-2025`, `code-irpp-is`
- `data/irpp_brackets.json` → barème + déductions
- `cnss.md` → cotisations déductibles

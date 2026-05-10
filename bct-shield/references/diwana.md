# Diwana / Douane Tunisienne — import équipement tech freelancer

## Cadre général

Toute importation en Tunisie est soumise à :
1. **Droits de douane** (selon HS code de la marchandise)
2. **TVA à l'importation** : 19% sur (CIF + droits de douane)
3. **Redevance prestation douanière (RPD)** : ~3% sur droits de douane
4. **Restrictions BCT** (Circulaire 2026-04 — voir `bct-circulaires.md`)

⚠️ **Mythe à débunker** : il **n'existe pas** de seuil de minimis à 1 000 TND ou tout autre montant. Toute importation, même symbolique, passe par déclaration en douane. [src: data/diwana_tariffs.json `myths_debunked`]

## Méthode de calcul — CIF

```
CIF = Coût marchandise + Insurance + Freight
Total à payer = CIF + (CIF × droit_douane_%) + (CIF × TVA 19%)
              + (CIF × droit_douane × RPD%)
```

### Exemple Laptop importé d'Amazon US — CIF 2 000 USD ≈ 6 200 TND

```
Droit de douane (HS 8471.30)  : 0%  →   0 TND
TVA 19% sur CIF                 : 19% → 1 178 TND
RPD ~3% sur droits             : 0   →   0 TND (car droit = 0)
                              Total taxes douane ≈ 1 178 TND
Coût final ≈ 6 200 + 1 178 = 7 378 TND
```

### Exemple Smartphone importé — CIF 800 USD ≈ 2 480 TND

```
Droit de douane (HS 8517.13)  : 20% →   496 TND
Base TVA                       : 2 480 + 496 = 2 976 TND
TVA 19%                        : 565 TND
RPD ~3% sur droits             : 15 TND
                              Total taxes ≈ 1 076 TND
Coût final ≈ 2 480 + 1 076 = 3 556 TND  (+ 43.4% vs CIF)
```

## Tarification — items courants freelance / dev

| Item | HS code indicatif | Droit douane | TVA | Charge totale approx. |
|---|---|---|---|---|
| Laptop / Ordinateur portable | 8471.30 | **0 %** | 19 % | **19 %** |
| Smartphone | 8517.13 | **20 %** | 19 % | **~42.8 %** |
| Ordinateur de bureau | 8471.41/49 | ~10 % | 19 % | ~30.9 % |
| Écran / moniteur | 8528.52 | [REQUIRES VERIFICATION] | 19 % | — |
| Clavier / souris | 8471.60 | [REQUIRES VERIFICATION] | 19 % | — |
| GPU / Carte graphique (pièce détachée) | 8473.30 | [REQUIRES VERIFICATION] | 19 % | — |
| Tablette / iPad | 8471.30 | [REQUIRES VERIFICATION — peut être assimilé à smartphone selon usage] | 19 % | — |

[src: data/diwana_tariffs.json + trade.gov + agenceecofin.com (décret 2017 effet 1er janv 2018)]

> Ces tarifs sont indicatifs. Le tarif officiel à jour est sur **douane.gov.tn/tarif-douanier/** — toujours vérifier avant commande à fort enjeu.

## Procédure d'importation

### Mode 1 — Colis postal / express (DHL, FedEx, La Poste)

- Le transporteur établit la **déclaration en douane** pour vous (avec frais d'établissement de 30-80 DT typiquement)
- Vous payez douanes + TVA + frais transporteur à la livraison
- **Délai dédouanement** : 2-15 jours selon transporteur et complexité

### Mode 2 — Importation directe (commande de l'étranger)

- Engagement d'un **transitaire en douane** agréé
- Déclaration sur SINDA (système intégré douane)
- Coût transitaire : 100-300 DT par dossier
- Adapté pour matériel professionnel cher

### Mode 3 — Achat lors d'un voyage (ramené par voyageur)

- **Tolérances pour usage personnel** existent mais sont limitées
- Effets personnels usagés : tolérance large
- Matériel neuf : tolérance ~200-300 EUR équivalent
- Au-delà : déclaration et droits applicables

[REQUIRES MANUAL LEGAL VERIFICATION: seuils exacts effets personnels 2026 — varient selon mode de transport et durée séjour étranger]

## Exonérations possibles

### Société totalement exportatrice (Code Investissement 2016-71)

- Exonération droits de douane + suspension TVA sur équipements professionnels
- Conditions : statut "totalement exportatrice" (>X% du CA en export — [REQUIRES VERIFICATION: seuil exact 2026])
- Procédure : agrément API (Agence Promotion Industrie)
- Réservé aux SUARL/SARL — patente non éligible

### Régimes douaniers économiques (RDE)

- **Admission temporaire** (AT) : import sans droits si réexport sous 6-24 mois
- **Perfectionnement actif** : import matières premières pour transformation et réexport
- Utile pour des cas spécifiques (prestations confiées avec matériel fourni)

## Restrictions BCT 2026-04 — interaction critique ⚠️

[src: bct_circulars.json + bct-circulaires.md]

La **Circulaire BCT 2026-04** restreint l'accès aux devises pour l'importation de **produits non prioritaires**. Concrètement :

- Douane peut autoriser l'import → MAIS banque peut refuser le transfert international
- Conséquence : impossibilité de payer le fournisseur étranger via canal bancaire officiel
- Workarounds (légaux) : utilisation de carte technologique (sous plafond), paiement via PPR Devises déjà alimenté, ou attendre allocation devises

**Avant tout import > 500 EUR de matériel tech**, vérifier :
1. Le HS code de l'item
2. La liste annexée à la Circulaire 2026-04
3. Le solde de votre carte technologique (plafond annuel)
4. Le solde de votre PPR Devises

## Sources

- `data/sources.json` → `douane-tarif`, `ict-duty-20pct-2018`, `trade-gov-tunisia-tariffs`, `thd-dedouanement-tic`, `ngp-douane-tunisie`, `bct-cir-2026-04`
- `data/diwana_tariffs.json` → schéma structuré complet
- `bct-shield/references/bct-circulaires.md` (interaction BCT)

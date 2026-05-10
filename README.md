# paperasse-tn

**Skills Claude pour la paperasse tunisienne** — freelancer, dev, jeune entrepreneur.
Fork TN du projet [paperasse](https://github.com/romainsimon/paperasse) (FR).

> فيبالك المحاسب يقولك "ما تعرفش، خلي بحالها" ؟ هذا outil يجاوبك في 30 ثانية، بأرقام، بدون لف ودوران.

---

## C'est quoi ?

Trois skills Claude qui couvrent les 80% de friction administrative que tu rencontres quand tu lances une activité freelance ou une petite société en Tunisie :

| Skill | Rôle | Quand l'invoquer |
|---|---|---|
| **`mo7aseb`** | Expert-comptable IA | Patente vs SUARL, IRPP, IS, TVA, CNSS, facture compliant |
| **`bct-shield`** | Compliance Change | Paiement Upwork/Stripe/Deel, compte devises, Diwana tech |
| **`3adel-ichhad`** | Notaire/Juriste IA | Statuts SUARL/SARL, inscription RNE, friction clerk |

Chaque skill : un `SKILL.md` court (rôle + workflow + guardrails), un dossier `references/` (le détail technique), des `templates/` partagés (facture, statuts, déclaration CNSS), un `data/` (JSON brackets IRPP, classes CNSS, circulaires BCT, tarifs Diwana, formats étatiques).

---

## Pourquoi

Une fiduciaire débutante c'est **800–2 000 DT/an** rien que pour la paperasse standard d'un freelance dev. 90% du travail est répétable : barèmes IRPP, formules CNSS, mentions facture, format statuts. Cet outil rend ce 90% gratuit, vérifiable, et auditablement sourcé.

L'objectif **n'est pas** de remplacer un expert-comptable OECT pour les cas complexes (audit fiscal, contentieux, restructuration). C'est de te donner le **vocabulaire et les chiffres exacts** pour ne pas te faire avoir, et savoir quand un vrai professionnel vaut son tarif.

---

## Installation

```bash
git clone <repo-url> paperasse-tn
cd paperasse-tn
cp templates/company.example.json company.json   # à compléter avec tes infos
```

Charge les skills dans ton client Claude (Claude Code, ou autre runtime supportant le format SKILL.md) :

```
/skill add paperasse-tn/mo7aseb
/skill add paperasse-tn/bct-shield
/skill add paperasse-tn/3adel-ichhad
```

Ou pointer directement le marketplace : `paperasse-tn/marketplace.json`.

---

## Usage

```
> J'ai 35 000 DT de CA en dev freelance, je suis seul. Patente ou SUARL ?
[mo7aseb répond avec calcul comparé IRPP/IS, CNSS, et seuil de bascule]

> Je viens de recevoir 4 000 USD d'Upwork sur mon compte BIAT. Que faire ?
[bct-shield rappelle la déréglementation déc 2025 + checklist pièces audit]

> Génère-moi les statuts SUARL pour un studio jeux vidéo solo, capital 1 000 DT.
[3adel-ichhad sort un template complet + bloc REQUIRES NOTAIRE SIGNATURE]
```

---

## Garde-fous

Trois marqueurs visibles partout dans les outputs :

- **`[REQUIRES MANUAL LEGAL VERIFICATION: ...]`** — chaque chiffre ou article incertain est explicitement flaggé, jamais caché dans la prose.
- **`[REQUIRES NOTAIRE SIGNATURE]`** — tout statut généré finit obligatoirement par ce bloc + checklist signature manuscrite × 3 exemplaires papier.
- **Format-canon** — chaque output respecte le canal réel (papier signé / téléservice / PDF / JSON) défini dans `data/output_formats.json`. Pas de XML inventé là où le RNE veut du papier.

Triple fact-check : article check → relevance check → hallucination check. Audit log dans `data/sources.json` avec `last_checked` et `status`.

---

## Architecture

```
paperasse-tn/
├── mo7aseb/                   skill "expert-comptable"
│   ├── SKILL.md
│   └── references/            patente, suarl, regime-forfaitaire, cnss, irpp, tva-tn
├── bct-shield/                skill "compliance change"
│   ├── SKILL.md
│   └── references/            bct-circulaires, compte-devises, diwana
├── 3adel-ichhad/              skill "notaire/juriste"
│   ├── SKILL.md
│   └── references/            rne, code-societes, statuts-suarl-clauses
├── data/                      JSON datasets (partagés)
│   ├── sources.json           audit log URLs + last_checked
│   ├── irpp_brackets.json     barème 2026 + IS rates
│   ├── cnss_classes.json      10 classes + SMIG × coeff × 2 × 14.71% × 3
│   ├── bct_circulars.json     Cir 2025-13, 2026-04, déréglementation déc 2025
│   ├── diwana_tariffs.json    HS 8471/8517, CIF, mythes débunkés
│   └── output_formats.json    format-canon (canal état OU défaut pratique)
├── templates/                 (partagés)
│   ├── facture-export-0pct.md
│   ├── facture-tva-19pct.md
│   ├── declaration-cnss-trim.md
│   ├── statuts-suarl.md
│   └── company.example.json
├── evals/
│   ├── config.yaml
│   ├── run_evals.py
│   ├── check_sources.py
│   └── cases/                 10 cas par skill
├── marketplace.json
├── LICENSE                    (MIT)
└── README.md
```

---

## Évaluations

```bash
pip install anthropic pyyaml
export ANTHROPIC_API_KEY=...

python evals/run_evals.py                       # all skills
python evals/run_evals.py --skill mo7aseb       # one skill
python evals/run_evals.py --skill bct-shield --case b01
python evals/run_evals.py --dry-run             # sanity check sans API
```

Rapports : `evals/runs/<timestamp>/summary.{json,md}`.

Link checker pour `data/sources.json` :

```bash
python evals/check_sources.py            # diagnostic
python evals/check_sources.py --update   # met à jour last_checked + status
```

---

## Sources

Tout ce qui est dans `data/sources.json` est sourcé. Sources principales :

- **finances.gov.tn** — Loi de Finances, barèmes IRPP/IS
- **cnss.tn** — classes indépendants, taux 14,71%
- **bct.gov.tn** — Code des Changes, circulaires
- **douane.gov.tn** — tarif douanier, HS codes
- **registre-entreprises.tn (RNE)** — procédure inscription
- **jort.nat.tn** — Journal Officiel

Toute info non sourcée = `[REQUIRES MANUAL LEGAL VERIFICATION]`.

---

## Date-pivots à retenir

- **Décembre 2025** — Déréglementation forex. Les freelances peuvent **détenir et dépenser** des devises sans conversion forcée. La majorité des conseils Reddit/forums **antérieurs à cette date sont obsolètes**.
- **Loi de Finances 2026** — Réforme régime forfaitaire (plafonds resserrés, conditions durcies pour services).
- **E-facture 2026** — Périmètre obligatoire en extension. Vérifier si ton entreprise est concernée.

---

## Disclaimer

> Cet outil **n'est pas** un substitut à un expert-comptable OECT, avocat, ou notaire agréé. Pour toute décision contraignante (signature de statuts, déclaration fiscale, recours), valide avec un professionnel. Les contributeurs ne sont pas responsables d'une utilisation directe sans vérification.

---

## Contribuer

PR bienvenues, surtout pour :
- Mise à jour des chiffres après chaque Loi de Finances annuelle
- Ajout de templates (statuts SARL multi-associés, contrat de domiciliation, etc.)
- Cas golden eval supplémentaires (focus secteurs hors dev : artisanat, e-commerce, conseil RH)
- Traduction Tounsi/AR des SKILL.md (v2)

---

## License

MIT — voir [LICENSE](./LICENSE).

Eval harness adapté de [romainsimon/paperasse](https://github.com/romainsimon/paperasse) (MIT).

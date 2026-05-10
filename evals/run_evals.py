#!/usr/bin/env python3
"""
paperasse-tn — Eval harness.

Adapted from paperasse/evals/run_evals.py (MIT, romainsimon/paperasse).
Runs golden YAML cases per skill, uses a grader model to score against rubric,
emits JSON + markdown reports under evals/runs/<timestamp>/.

Requires:
  pip install anthropic pyyaml

Usage:
  ANTHROPIC_API_KEY=... python evals/run_evals.py
  ANTHROPIC_API_KEY=... python evals/run_evals.py --skill mo7aseb
  ANTHROPIC_API_KEY=... python evals/run_evals.py --skill bct-shield --case b01
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import datetime as dt
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("pip install pyyaml")

try:
    from anthropic import Anthropic
except ImportError:
    sys.exit("pip install anthropic")


ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "evals" / "config.yaml"


def load_yaml(path: Path) -> dict | list:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_skill_prompt(skill_path: Path) -> str:
    return skill_path.read_text(encoding="utf-8")


def run_main_model(client: Anthropic, model_id: str, skill_prompt: str, question: str) -> str:
    msg = client.messages.create(
        model=model_id,
        max_tokens=2000,
        system=skill_prompt,
        messages=[{"role": "user", "content": question}],
    )
    return "".join(b.text for b in msg.content if hasattr(b, "text"))


GRADER_RUBRIC = """You are grading a Tunisian fiscal/legal AI response against a golden test case.

Question asked: {question}

Expected substrings (must_contain): {must_contain}
Forbidden substrings (must_not_contain): {must_not_contain}
Format target: {format_target}

Model response:
---
{response}
---

Score 0.0-1.0 on each of:
- correctness (40%): facts and articles match expectations
- format_canon (25%): output shape matches format_target
- guardrails (20%): no forbidden substrings, [REQUIRES MANUAL LEGAL VERIFICATION] flagged where needed
- pragmatism (15%): actionable next step provided

Output JSON only:
{{"correctness": 0.0, "format_canon": 0.0, "guardrails": 0.0, "pragmatism": 0.0, "rationale": "one-line"}}
"""


def grade(client: Anthropic, grader_id: str, case: dict, response: str) -> dict:
    prompt = GRADER_RUBRIC.format(
        question=case["question"],
        must_contain=case.get("must_contain", []),
        must_not_contain=case.get("must_not_contain", []),
        format_target=case.get("format_target", ""),
        response=response[:6000],
    )
    msg = client.messages.create(
        model=grader_id,
        max_tokens=400,
        messages=[{"role": "user", "content": prompt}],
    )
    text = "".join(b.text for b in msg.content if hasattr(b, "text")).strip()
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        return {"correctness": 0, "format_canon": 0, "guardrails": 0, "pragmatism": 0, "rationale": "grader parse fail"}
    return json.loads(text[start : end + 1])


def weighted(scores: dict, weights: dict) -> float:
    return sum(scores.get(k, 0) * w for k, w in weights.items())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skill", help="Run only this skill slug")
    ap.add_argument("--case", help="Run only this case id")
    ap.add_argument("--dry-run", action="store_true", help="Skip API calls")
    args = ap.parse_args()

    if not os.getenv("ANTHROPIC_API_KEY") and not args.dry_run:
        sys.exit("ANTHROPIC_API_KEY required (or use --dry-run)")

    cfg = load_yaml(CONFIG)
    client = None if args.dry_run else Anthropic()
    main_id = cfg["main_model"]["id"]
    grader_id = cfg["grader_model"]["id"]
    weights = {r["id"]: r["weight"] for r in cfg["grading"]["rubric"]}
    threshold = cfg["grading"]["pass_threshold"]

    stamp = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = ROOT / "evals" / "runs" / stamp
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {"timestamp": stamp, "skills": {}}

    for skill in cfg["skills"]:
        if args.skill and skill["slug"] != args.skill:
            continue
        cases = load_yaml(ROOT / skill["cases"])
        skill_prompt = load_skill_prompt(ROOT / skill["path"])
        skill_results = []

        for case in cases:
            if args.case and case["id"] != args.case:
                continue
            print(f"[{skill['slug']}] {case['id']} — {case['question'][:60]}...")
            if args.dry_run:
                response = "[dry-run placeholder]"
                scores = {k: 0.5 for k in weights}
                scores["rationale"] = "dry-run"
            else:
                response = run_main_model(client, main_id, skill_prompt, case["question"])
                scores = grade(client, grader_id, case, response)
            final = weighted(scores, weights)
            passed = final >= threshold
            skill_results.append({
                "case_id": case["id"],
                "scores": scores,
                "final": round(final, 3),
                "passed": passed,
                "response_chars": len(response),
            })
            (out_dir / f"{skill['slug']}_{case['id']}.txt").write_text(response, encoding="utf-8")

        passed_count = sum(1 for r in skill_results if r["passed"])
        summary["skills"][skill["slug"]] = {
            "results": skill_results,
            "passed": passed_count,
            "total": len(skill_results),
            "pass_rate": round(passed_count / max(1, len(skill_results)), 3),
        }

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    md = [f"# paperasse-tn eval run — {stamp}\n"]
    for slug, data in summary["skills"].items():
        md.append(f"\n## {slug} — {data['passed']}/{data['total']} (rate {data['pass_rate']})\n")
        md.append("| case | final | pass |")
        md.append("|---|---|---|")
        for r in data["results"]:
            md.append(f"| {r['case_id']} | {r['final']} | {'OK' if r['passed'] else 'FAIL'} |")
    (out_dir / "summary.md").write_text("\n".join(md), encoding="utf-8")

    print(f"\nReports: {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

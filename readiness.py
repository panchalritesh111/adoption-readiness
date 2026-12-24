#!/usr/bin/env python3
"""AI Adoption Readiness Assessment.

Project #9 of 10 in the EB-1-related AI / business / agentic AI / automation
series. Scores an organisation's readiness to adopt AI across five dimensions
from a small JSON questionnaire (each answer 0-5) and prints a report with
the weakest dimensions first and a concrete next step for each.

Honest by design: it scores only the answers supplied, flags missing
dimensions instead of guessing, and never claims a benchmark it does not have.
"""
import argparse
import json
import sys

DIMENSIONS = {
    "leadership": "Leadership & strategy",
    "data": "Data readiness",
    "people": "People & skills",
    "process": "Process & operations",
    "governance": "Governance & risk",
}

NEXT_STEPS = {
    "leadership": "Name one executive sponsor and one measurable AI goal for the next quarter.",
    "data": "Pick one use case and audit whether its data is complete, labelled, and accessible.",
    "people": "Run a short skills survey and train the team that will use the first AI tool.",
    "process": "Map the target workflow end to end and mark where a human must stay in the loop.",
    "governance": "Write a one-page AI use policy: approved tools, data rules, and who reviews output.",
}


def score(answers):
    """Return (per-dimension averages, overall 0-100 or None, missing list)."""
    per_dim, missing = {}, []
    for key in DIMENSIONS:
        values = answers.get(key)
        if not values:
            missing.append(key)
            continue
        cleaned = []
        for v in values:
            if not isinstance(v, (int, float)) or not 0 <= v <= 5:
                raise ValueError(f"{key}: answers must be numbers from 0 to 5, got {v!r}")
            cleaned.append(float(v))
        per_dim[key] = sum(cleaned) / len(cleaned)
    if missing:
        return per_dim, None, missing
    overall = round(sum(per_dim.values()) / len(per_dim) / 5 * 100)
    return per_dim, overall, missing


def band(overall):
    if overall >= 75:
        return "Ready to scale"
    if overall >= 55:
        return "Ready for a focused pilot"
    if overall >= 35:
        return "Foundations first"
    return "Not ready yet"


def report(org, answers):
    per_dim, overall, missing = score(answers)
    lines = [f"AI Adoption Readiness — {org}", ""]
    if overall is None:
        lines.append("Incomplete: no answers for " +
                     ", ".join(DIMENSIONS[m] for m in missing) +
                     ". No overall score is given rather than guessing.")
    else:
        lines.append(f"Overall: {overall}/100 — {band(overall)}")
    lines.append("")
    for key, avg in sorted(per_dim.items(), key=lambda kv: kv[1]):
        lines.append(f"- {DIMENSIONS[key]}: {avg:.1f}/5")
        if avg < 3.5:
            lines.append(f"  Next step: {NEXT_STEPS[key]}")
    lines += ["", "Scores reflect only the answers supplied; "
                  "they are not a benchmark against other organisations."]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answers", help="JSON file: {dimension: [0-5 answers]}")
    parser.add_argument("--org", default="Your organisation")
    args = parser.parse_args(argv)
    with open(args.answers, encoding="utf-8") as fh:
        answers = json.load(fh)
    try:
        print(report(args.org, answers))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

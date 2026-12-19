"""Interactive training and reproducible scoring; no input other than choices."""

import argparse
from pathlib import Path
import json
import sys

from .cases import CASES
from .core import Session, TrainingError, export_progress, score_plan


def interactive(case_id):
    session = Session(case_id)
    print(f"\n{session.case.title}\n{session.case.scenario}")
    while not session.completed:
        step = session.current
        print(f"\nDecisão {len(session.answers)+1}/{len(session.case.steps)}: {step.question}")
        for ix, option in enumerate(step.options):
            print(f"  {chr(ord('A') + ix)}: {option.text}")
        while True:
            try:
                choice = input("A/B/C | H: dica | Q: parar > ").strip().upper()
            except EOFError:
                return session.progress()
            if choice == "Q":
                return session.progress()
            try:
                if choice == "H":
                    print(f"Dica: {session.hint()}")
                    continue
                result = session.answer(choice)
                print(f"Feedback: {result['feedback']} (+{result['earned_points']}/{2})")
                break
            except TrainingError as exc:
                print(str(exc))
    return session.progress()


def parse_pairs(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise TrainingError("Duplicate JSON field")
        data[key] = value
    return data


def main():
    parser = argparse.ArgumentParser(description="Pratique atendimento técnico remoto fictício.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    run = sub.add_parser("run")
    run.add_argument("case", choices=CASES.keys())
    run.add_argument("--export")
    score = sub.add_parser("score")
    score.add_argument("plan")
    score.add_argument("--export")
    args = parser.parse_args()
    try:
        if args.command == "list":
            for identifier, case in CASES.items():
                print(f"{identifier}: {case.title}")
            return 0
        if args.command == "run":
            report = interactive(args.case)
        else:
            with Path(args.plan).open("rb") as f:
                raw = f.read(65537)
            if len(raw) > 65536:
                raise TrainingError("Plan too large")
            report = score_plan(json.loads(raw.decode("utf-8"), object_pairs_hook=parse_pairs))
        if args.export:
            export_progress(report, args.export)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except (TrainingError, OSError, ValueError, RecursionError) as exc:
        print(f"Helpdesk Academy: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

"""Scoring and progress for bounded synthetic training choices."""

from pathlib import Path
import json
from typing import Any

from .cases import CASES


class TrainingError(Exception):
    pass


class Session:
    def __init__(self, case_id: str):
        if not isinstance(case_id, str) or case_id not in CASES:
            raise TrainingError("Unknown case")
        self.case_id = case_id
        self.case = CASES[case_id]
        self.answers: list[dict[str, Any]] = []
        self.hints_used = 0

    @property
    def completed(self) -> bool:
        return len(self.answers) == len(self.case.steps)

    @property
    def current(self):
        if self.completed:
            raise TrainingError("Case completed")
        return self.case.steps[len(self.answers)]

    def hint(self) -> str:
        step = self.current
        if self.hints_used >= len(step.hints):
            raise TrainingError("No more hints for this decision")
        hint = step.hints[self.hints_used]
        self.hints_used += 1
        return hint

    def answer(self, choice: str) -> dict[str, Any]:
        step = self.current
        if not isinstance(choice, str) or choice not in {"A", "B", "C"}:
            raise TrainingError("Choose A, B or C")
        opt = step.options[ord(choice) - ord("A")]
        # As dicas incentivam a aprendizagem; a penalidade não ultrapassa um ponto por decisão.
        earned = max(0, opt.points - min(self.hints_used, 1))
        result = {"step": len(self.answers) + 1, "choice": choice, "base_points": opt.points,
                  "hints_used": self.hints_used, "earned_points": earned}
        self.answers.append(result)
        self.hints_used = 0
        return {**result, "feedback": opt.feedback}

    def progress(self) -> dict[str, Any]:
        return {"case_id": self.case_id, "complete": self.completed,
                "answered": len(self.answers), "total_steps": len(self.case.steps),
                "points": sum(a["earned_points"] for a in self.answers),
                "max_points": len(self.case.steps) * 2, "decisions": [dict(a) for a in self.answers]}


def score_plan(plan: Any) -> dict[str, Any]:
    if not isinstance(plan, dict) or set(plan) != {"case_id", "decisions"}:
        raise TrainingError("Plan must specify case_id and decisions only")
    if not isinstance(plan["case_id"], str):
        raise TrainingError("Invalid case ID")
    session = Session(plan["case_id"])
    decisions = plan["decisions"]
    if not isinstance(decisions, list) or len(decisions) > len(session.case.steps):
        raise TrainingError("Invalid decision count")
    for record in decisions:
        if (not isinstance(record, dict) or set(record) != {"choice", "hints"}
            or type(record["hints"]) is not int or not 0 <= record["hints"] <= 2):
            raise TrainingError("Each decision requires A/B/C choice and 0–2 hints")
        for _ in range(record["hints"]):
            session.hint()
        session.answer(record["choice"])
    return session.progress()


def export_progress(report: dict[str, Any], path: str | Path):
    """Write a new local JSON progress file; never overwrite."""
    with Path(path).open("x", encoding="utf-8") as output:
        json.dump({"schema_version": 1, "synthetic_training_only": True, "progress": report},
                  output, indent=2, ensure_ascii=False)
        output.write("\n")

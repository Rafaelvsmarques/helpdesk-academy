import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from helpdesk_academy import Session, TrainingError, export_progress, score_plan
from helpdesk_academy.cases import CASES


class AcademyTests(unittest.TestCase):
    def test_five_complete_cases_and_rubrics(self):
        self.assertEqual(len(CASES), 5)
        for case in CASES.values():
            self.assertEqual(len(case.steps), 3)
            for step in case.steps:
                self.assertEqual(len(step.hints), 2)
                self.assertEqual(sorted(x.points for x in step.options), [0, 1, 2])
                self.assertTrue(all(x.feedback for x in step.options))

    def test_best_answers_achieve_max_for_all_cases(self):
        for case_id, case in CASES.items():
            with self.subTest(case=case_id):
                session = Session(case_id)
                for step in case.steps:
                    ix = next(i for i, option in enumerate(step.options) if option.points == 2)
                    session.answer(chr(ord("A") + ix))
                self.assertEqual(session.progress()["points"], 6)
                self.assertTrue(session.completed)

    def test_unsafe_answers_score_zero(self):
        for case_id, case in CASES.items():
            session = Session(case_id)
            for step in case.steps:
                ix = next(i for i, option in enumerate(step.options) if option.points == 0)
                session.answer(chr(ord("A") + ix))
            self.assertEqual(session.progress()["points"], 0)

    def test_hints_progressive_and_bounded(self):
        s = Session("dns")
        self.assertEqual(s.hint(), s.current.hints[0])
        self.assertEqual(s.hint(), s.current.hints[1])
        with self.assertRaises(TrainingError):
            s.hint()
        result = s.answer("A")
        self.assertEqual(result["hints_used"], 2)
        self.assertEqual(result["earned_points"], 1)
        self.assertEqual(s.hints_used, 0)

    def test_partial_answer_with_hint_is_nonnegative(self):
        s = Session("dns")
        s.hint()
        self.assertEqual(s.answer("B")["earned_points"], 0)
        s2 = Session("dns")
        s2.hint()
        self.assertEqual(s2.answer("C")["earned_points"], 0)

    def test_feedback_and_partial_progress(self):
        s = Session("dns")
        result = s.answer("A")
        self.assertTrue(result["feedback"])
        report = s.progress()
        self.assertEqual(report["points"], 2)
        self.assertFalse(report["complete"])
        self.assertEqual(report["answered"], 1)

    def test_invalid_choice_does_not_advance(self):
        s = Session("dns")
        for choice in ("D", "A;command", None, []):
            with self.assertRaises(TrainingError):
                s.answer(choice)
        self.assertEqual(s.progress()["answered"], 0)

    def test_finished_session_rejects_next_action(self):
        s = Session("dns")
        for choice in "ABC":
            s.answer(choice)
        self.assertTrue(s.completed)
        with self.assertRaises(TrainingError):
            s.answer("A")
        with self.assertRaises(TrainingError):
            s.hint()

    def test_example_plan_deterministic(self):
        plan = json.loads(Path("examples/dns-plan.json").read_text())
        result = score_plan(plan)
        self.assertEqual(result, score_plan(plan))
        self.assertEqual(result["points"], 5)
        self.assertTrue(result["complete"])

    def test_invalid_plan_fields_and_counts(self):
        for plan in ({"case_id": "not-real", "decisions":[]}, {"case_id": "dns", "decisions":[], "email":"redacted"},
                     {"case_id": "dns", "decisions":[{"choice":"A", "hints":True}]},
                     {"case_id":"dns","decisions":[{"choice":"A","hints":3}]},
                     {"case_id":"dns","decisions":[{"choice":"A","hints":0}]*4},
                     {"case_id":"dns","decisions":[{"choice":"free text","hints":0}]}):
            with self.subTest(plan=plan):
                with self.assertRaises(TrainingError):
                    score_plan(plan)

    def test_export_no_sensitive_free_text_or_overwrite(self):
        s = Session("vpn")
        s.answer("A")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "progress.json"
            export_progress(s.progress(), path)
            contents = json.loads(path.read_text())
            self.assertTrue(contents["synthetic_training_only"])
            self.assertEqual(set(contents["progress"]), {"case_id","complete","answered","total_steps","points","max_points","decisions"})
            self.assertEqual(contents["progress"]["decisions"], [{"step":1,"choice":"A","base_points":2,"hints_used":0,"earned_points":2}])
            with self.assertRaises(FileExistsError):
                export_progress(s.progress(), path)

    def test_cli_list_and_score_export(self):
        result = subprocess.run([sys.executable, "-m", "helpdesk_academy", "list"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(len(result.stdout.splitlines()), 5)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "progress.json"
            cmd = [sys.executable, "-m", "helpdesk_academy", "score", "examples/dns-plan.json", "--export", str(path)]
            result = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["points"], 5)
            self.assertTrue(path.exists())
            self.assertEqual(subprocess.run(cmd, capture_output=True, text=True).returncode, 2)

    def test_cli_interactive_hints_and_complete(self):
        result = subprocess.run([sys.executable, "-m", "helpdesk_academy", "run", "dns"], input="H\nA\nB\nC\n", capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn("Dica:", result.stdout)
        self.assertIn('"points": 5', result.stdout)
        self.assertIn('"complete": true', result.stdout)

    def test_cli_partial_exit(self):
        result = subprocess.run([sys.executable, "-m", "helpdesk_academy", "run", "dns"], input="A\nQ\n", capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn('"answered": 1', result.stdout)
        self.assertIn('"complete": false', result.stdout)

    def test_cli_duplicate_json_key_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text('{"case_id":"dns","case_id":"vpn","decisions":[]}')
            result = subprocess.run([sys.executable, "-m", "helpdesk_academy", "score", str(path)], capture_output=True)
            self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()

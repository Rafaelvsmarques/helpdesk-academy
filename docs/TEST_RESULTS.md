# Local test run / Execução local

Python 3.12.16

Command: `python3 -m unittest discover -s tests -v`

Exit code: 0

```text
test_best_answers_achieve_max_for_all_cases (test_academy.AcademyTests.test_best_answers_achieve_max_for_all_cases) ... ok
test_cli_duplicate_json_key_rejected (test_academy.AcademyTests.test_cli_duplicate_json_key_rejected) ... ok
test_cli_interactive_hints_and_complete (test_academy.AcademyTests.test_cli_interactive_hints_and_complete) ... ok
test_cli_list_and_score_export (test_academy.AcademyTests.test_cli_list_and_score_export) ... ok
test_cli_partial_exit (test_academy.AcademyTests.test_cli_partial_exit) ... ok
test_example_plan_deterministic (test_academy.AcademyTests.test_example_plan_deterministic) ... ok
test_export_no_sensitive_free_text_or_overwrite (test_academy.AcademyTests.test_export_no_sensitive_free_text_or_overwrite) ... ok
test_feedback_and_partial_progress (test_academy.AcademyTests.test_feedback_and_partial_progress) ... ok
test_finished_session_rejects_next_action (test_academy.AcademyTests.test_finished_session_rejects_next_action) ... ok
test_five_complete_cases_and_rubrics (test_academy.AcademyTests.test_five_complete_cases_and_rubrics) ... ok
test_hints_progressive_and_bounded (test_academy.AcademyTests.test_hints_progressive_and_bounded) ... ok
test_invalid_choice_does_not_advance (test_academy.AcademyTests.test_invalid_choice_does_not_advance) ... ok
test_invalid_plan_fields_and_counts (test_academy.AcademyTests.test_invalid_plan_fields_and_counts) ... ok
test_partial_answer_with_hint_is_nonnegative (test_academy.AcademyTests.test_partial_answer_with_hint_is_nonnegative) ... ok
test_unsafe_answers_score_zero (test_academy.AcademyTests.test_unsafe_answers_score_zero) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.353s

OK
```

Hosted CI has not been executed in this environment. Test results concern software behavior, not educational efficacy.

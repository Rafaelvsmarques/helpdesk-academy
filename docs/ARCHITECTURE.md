# Design / Arquitetura

## Scenario
A prospective support technician practices decisions on fictional incidents without connecting to any production environment. Focus is evidence gathering, risk recognition, clear escalation and post-change verification.

## ADR-001: fixed data, not a model
Five synthetic case records with three stages each are Python dataclasses. Every decision has exactly three scored options and two hints. Fixed data supports repeatability, offline use and transparent review, at the cost of no adaptive branching or dynamic feedback.

## ADR-002: small explicit rubric
Base points 0/1/2 for inappropriate, partial and well-supported choices; penalty capped at one point for hints. Scores are didactic author-defined labels. No claim of real-world competency or learning outcome. Tests verify best/unsafe options for each case, hint behavior and deterministic scoring.

## ADR-003: structured local progress
The session records case ID, decision count, completion, answer letters and point totals. No names, email, free text, organization, authentication data or actual ticket contents. Exports use exclusive file creation; invalid plans fail without creating a report. Partial completion remains clearly marked.

## Metrics
Cases completed, decisions answered, maximum points and earned points. Use a hand-labeled expected plan to reproduce results. These are mechanics of practice, not measurements of hiring probability or educational effect.

## Roadmap
1. Independent review of scenarios and rubric by experienced support instructors.
2. More localized languages, accessible UI and branching case narratives.
3. Optional locally stored progress by pseudonymous learner ID following privacy review.
4. Collect consent-based practice feedback and validate learning outcomes in an appropriate study.
5. Expand role-specific simulations and adapt reviewed platform procedures — never real unapproved credentials or infrastructure.

## Commercial hypothesis
Potential use in self-study or a training provider's reviewed curriculum. Requires validation with educators, learning accessibility and practical assessment; no adoption, revenues or hiring outcomes established.

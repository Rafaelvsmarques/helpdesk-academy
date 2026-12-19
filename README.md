# Helpdesk Academy

**Simulador de atendimento N1/N2 | Offline IT support practice simulator**

Laboratório educativo com cinco casos fictícios de suporte técnico remoto. Escolha decisões progressivamente, consulte dicas quando necessário, receba feedback baseado em uma rubrica e exporte o progresso local. Os casos priorizam triagem, privacidade, escalamento, mudanças autorizadas e verificação da recuperação.

An offline educational practice lab with five fictional remote IT support scenarios. Make sequential decisions, request hints, receive rubric explanations, and export progress locally. This is not a certification, hiring assessment or proven educational intervention.

## Executar / Run

Python 3.10+, no external dependencies. From repository root:

```sh
python -m helpdesk_academy list
python -m helpdesk_academy run dns
python -m helpdesk_academy run vpn --export progress.json
python -m helpdesk_academy score examples/dns-plan.json
python -m unittest discover -s tests -v
```

In interactive mode use **A/B/C** for a decision, **H** for a progressive hint, **Q** to stop with partial progress. The content and hints are in Portuguese. The README and guide context are bilingual.

Use **A/B/C** para decidir, **H** para dica e **Q** para encerrar com progresso parcial. A saída JSON utiliza identificadores estruturados e não solicita dados pessoais. Um arquivo existente não é sobrescrito.

## Casos / Cases

| ID | Scenario | Skills |
| --- | --- | --- |
| dns | Internal application name-resolution failure | Scope, connectivity, DNS checks, escalation |
| api401 | Fictional HTTP 401 integration incident | Authentication troubleshooting, secret protection |
| vpn | VPN and changed MFA device | Secure identity recovery, authorized escalation |
| storage | 92% storage usage in a fictional monitor | Capacity, impact, retention policy |
| printer | Shared print queue blocked | Privacy, triage, recovery validation |

Each case has three decision points with three options, two progressive hints, and a feedback explanation for each option.

## Scoring / Pontuação

Each decision: 2 points for a well-supported choice, 1 for a partial response, 0 for an unjustified/unsafe action. Asking for either hint reduces the score by at most one point for that decision; score never drops below zero. Each complete case has a maximum of six points. The rubric rewards independent decision-making without preventing learning by hints. No passing threshold or ability ranking is provided.

O modo `score` avalia um plano JSON com escolhas A/B/C e contagem de dicas de 0 a 2 para reprodução determinística. O [exemplo](examples/dns-plan.json) produz 5/6; o resultado não comprova aptidão profissional.

## Architecture / Arquitetura

```mermaid
flowchart LR
    C[Fictional scenario and rubric] --> S[Session decision state]
    U[Choice or hint] --> S
    S --> R[Deterministic score and feedback]
    R --> P[Local progress JSON]
```

- `helpdesk_academy/cases.py`: fixed Portuguese-language cases/options/hints.
- `helpdesk_academy/core.py`: state, validation, rubric and export.
- `helpdesk_academy/__main__.py`: CLI and reproducible plan evaluation.
- `tests/`: automated state, score, input validation, export and CLI tests.

## Limitações / Limitations

As situações são simplificadas e não adaptam ramificações ou pontuações aos procedimentos de uma empresa real. Não há integração com sistemas de tickets, execução de comandos, rede, IA em tempo de execução, coleta de identidade ou análise de usuários. Nenhuma eficácia educacional, melhora de contratação ou equivalência a certificações foi demonstrada.

The rubric is an author-defined learning aid and has not been validated against professional performance. Cases are linear fixed simulations, not company-specific runbooks or real technical actions. The advice is intentionally limited to safe investigation and authorized change processes. No learner personal data is required.

Read [architecture](docs/ARCHITECTURE.md), [security](SECURITY.md), [AI provenance](AI_USAGE.md), [interview guide](INTERVIEW_GUIDE.md), and [test evidence](docs/TEST_RESULTS.md). Hosted CI configuration is included; remote runs are not claimed. MIT license.

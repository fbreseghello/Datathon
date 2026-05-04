# OWASP Top 10 para LLMs

| Ameaca | Risco no projeto | Mitigacao |
| --- | --- | --- |
| Prompt Injection | Usuario tenta sobrescrever instrucoes | `InputGuardrail`, escopo de tools e testes adversariais |
| Sensitive Information Disclosure | Resposta pode conter PII | `OutputGuardrail`, anonimizacao e politica de logs |
| Insecure Output Handling | Output usado por sistemas downstream | Validacao de schema e separacao de comandos |
| Excessive Agency | Agente executa acoes alem do necessario | Tools somente leitura por padrao e approval gate |
| Supply Chain | Dependencias de LLM/ML vulneraveis | Bandit, pinning minimo, revisao de dependencias |

## Evidencias

- Testes em `tests/test_guardrails.py`.
- Security scan no GitHub Actions.
- Red teaming documentado em `docs/RED_TEAM_REPORT.md`.

# Arquitetura

```mermaid
flowchart TD
  A[Dados via DVC] --> B[Feature Engineering]
  B --> C[Baseline + MLflow]
  C --> D[FastAPI]
  E[Golden Set] --> F[RAG Pipeline]
  F --> G[Agente ReAct + 3 Tools]
  G --> D
  D --> H[Prometheus Metrics]
  B --> I[Drift PSI/Evidently]
  D --> J[Guardrails]
  C --> K[Model Card]
  J --> L[System Card]
```

## Decisoes

- API e agente funcionam em modo local deterministico para facilitar demo e testes.
- Integracoes pesadas ficam opcionais, ativadas por extras do `pyproject.toml`.
- Dados reais nao entram no Git; o repo guarda apenas fixtures e golden set.
- O baseline existe para estabelecer governanca e comparacao, nao para maximizar score.

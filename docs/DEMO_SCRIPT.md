# Roteiro da Demo

## 1. Problema

O desafio pede maturidade MLOps/LLMOps para um problema real de empresa.
Como os dados oficiais nao foram disponibilizados no material recebido, a equipe
entregou uma arquitetura completa, executavel e pronta para receber o dataset.

## 2. Abordagem

- Pipeline reprodutivel com DVC, configs e MLflow.
- API FastAPI com endpoints de predicao, chat, health e metricas.
- Agente ReAct com 3 tools e RAG.
- Golden set sintetico com 20 pares para demonstrar avaliacao.
- Guardrails de input/output e mascaramento de PII.
- Drift detection por PSI e adaptador Evidently.
- CI com lint, type check, security scan e testes.

## 3. Demo

1. Abrir `http://127.0.0.1:8000/docs`.
2. Mostrar `/health`.
3. Chamar `/chat` com: `Quais metricas operacionais monitorar?`.
4. Chamar `/chat` com prompt injection e mostrar bloqueio.
5. Mostrar `/metrics` com Prometheus.
6. Mostrar `docs/ARCHITECTURE.md`, `MODEL_CARD.md` e `SYSTEM_CARD.md`.

## 4. Resultados

- 12 testes automatizados passando.
- Cobertura acima do minimo definido no PDF.
- Ruff, mypy e Bandit sem falhas.
- API validada localmente.

## 5. Impacto

A entrega reduz o risco de trabalho ad-hoc: mesmo sem os dados oficiais, a
equipe demonstrou reproducibilidade, governanca, observabilidade, seguranca e
capacidade de evoluir rapidamente quando o dataset real for liberado.

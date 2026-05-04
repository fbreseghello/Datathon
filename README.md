# Datathon Fase 5

Base de projeto para cumprir o guia do Datathon: dados e baseline, LLM/agente,
avaliacao, observabilidade, seguranca, governanca e documentacao.

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev,llm,monitoring,security]"
make test
make serve
```

API local: `http://127.0.0.1:8000/docs`.

## Estrutura

- `src/features`: feature engineering e contratos de schema.
- `src/models`: baseline, treino e logging MLflow.
- `src/agent`: agente ReAct, tools e RAG simples.
- `src/serving`: FastAPI para inferencia e chat.
- `src/monitoring`: metricas Prometheus e drift.
- `src/security`: guardrails e deteccao/anomizacao de PII.
- `evaluation`: golden set, RAGAS, LLM-as-judge e testes A/B.
- `docs`: Model Card, System Card, LGPD, OWASP e red teaming.

## Checklist do PDF

- [x] Estrutura recomendada do repositorio.
- [x] Pipeline de features, baseline e treino com MLflow.
- [x] Agente com ao menos 3 tools e RAG plugavel.
- [x] API FastAPI documentada.
- [x] CI com lint, type check, security scan e testes.
- [x] Monitoramento com Prometheus e drift PSI/Evidently opcional.
- [x] Guardrails de input/output.
- [x] Golden set inicial com 20 pares.
- [x] Docs de governanca, LGPD, OWASP, red team, Model Card e System Card.

## Escopo da entrega

Os dados oficiais da empresa convidada nao foram disponibilizados junto com o PDF
recebido pelo grupo. Por isso, esta entrega prioriza uma arquitetura completa,
executavel e reprodutivel, com fixtures e golden set sinteticos para demonstrar
o fluxo end-to-end.

Quando os dados reais forem disponibilizados, a substituicao deve acontecer em:

- `data/raw`: entrada dos dados versionados por DVC.
- `configs/model_config.yaml`: target, features e metricas de negocio.
- `data/golden_set/golden_set.json`: perguntas e respostas do dominio real.
- `docs/`: evidencias reais de metricas, LGPD, riscos e limitacoes.

## Proximos passos com dados reais

1. Colocar dados brutos em `data/raw` e versionar com DVC.
2. Atualizar `configs/model_config.yaml` com alvo, features e metricas de negocio.
3. Substituir fixtures sinteticas pelos contratos do dominio real.
4. Rodar `make train` e registrar metricas no MLflow.
5. Revisar os documentos em `docs/` com evidencias reais do experimento.

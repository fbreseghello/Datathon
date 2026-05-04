# System Card

## Visao geral

Sistema de referencia para o Datathon Fase 5 com pipeline de ML, agente ReAct,
RAG, API FastAPI, observabilidade, guardrails e documentacao de governanca.

Como o PDF recebido nao disponibiliza fonte, link ou instrucao de acesso aos
dados da empresa, a entrega demonstra o sistema end-to-end com dados sinteticos
e pontos claros de substituicao por dados reais.

## Componentes

- Dados: `data/raw`, `data/processed`, `data/golden_set`, versionados com DVC.
- Features: `src/features/feature_engineering.py`.
- Modelo: `src/models/train.py` com MLflow tracking.
- Agente: `src/agent/react_agent.py` com 3 tools e RAG.
- Serving: `src/serving/app.py`.
- Monitoramento: Prometheus, PSI e adaptador Evidently.
- Seguranca: guardrails de input e output.

## Fluxo

1. Dados brutos entram via DVC.
2. Features sao geradas e validadas.
3. Baseline e treinado e registrado no MLflow.
4. API expõe predicao e chat.
5. Agente consulta tools e RAG.
6. Metricas sao exportadas para Prometheus.
7. Drift e avaliado e pode acionar retraining.

## Riscos e controles

- Prompt injection: bloqueio por padroes suspeitos.
- Vazamento de PII: anonimizacao de email, telefone e CPF.
- Drift silencioso: PSI e Evidently.
- Modelo sem lineage: tags obrigatorias no MLflow.
- Mudancas sem qualidade: CI com lint, type check, bandit e testes.

## Approval gates

- Promover modelo apenas quando o challenger superar o champion em metrica acordada.
- Exigir revisao humana para modelos de risco medio ou superior.
- Exigir Model Card atualizado antes de demo ou deploy.

## Condicao de producao

Este sistema nao deve ser promovido para producao sem dataset real, EDA do
problema da empresa, validacao de metricas de negocio e revisao LGPD especifica.

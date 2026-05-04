# Model Card

## Modelo

- Nome: `datathon-baseline`
- Tipo: classificacao tabular baseline
- Framework: scikit-learn
- Versao inicial: `0.1.0`
- Owner: `grupo-XX`
- Nivel de risco: medio ate validacao com dados reais

## Uso pretendido

Estabelecer baseline tecnico e ponto de comparacao para modelos e agentes do Datathon.
O modelo nao deve ser usado em producao sem dados reais, validacao de vies, explicabilidade
e aprovacao humana.

## Dados

- Desenvolvimento local: fixtures sinteticas.
- Producao/staging: dados da empresa versionados via DVC.
- Metadata obrigatoria: versao dos dados, commit do codigo, metricas, owner e aprovador.

Os dados oficiais da empresa nao foram disponibilizados junto com o material
recebido. As evidencias atuais demonstram maturidade de pipeline e governanca
com dados sinteticos, deixando o caminho pronto para retreino assim que houver
dataset real.

## Metricas

Registrar no MLflow:

- AUC
- Precision
- Recall
- F1
- Metricas de negocio definidas no kickoff

## Limitacoes

O baseline e intencionalmente simples. Ele serve para governanca, reproducibilidade
e comparacao champion-challenger, nao como solucao final.

A ausencia de dados reais impede conclusoes de negocio ou performance produtiva.

## Monitoramento

- Latencia, throughput e erros na API.
- Drift por PSI: warning acima de `0.1`, trigger de retraining acima de `0.2`.
- Avaliacao periodica de performance contra golden set.

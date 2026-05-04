# Plano LGPD

## Bases e principios

- Minimizar coleta e uso de dados pessoais.
- Usar dados sinteticos no desenvolvimento local.
- Anonimizar ou pseudonimizar dados em staging.
- Registrar finalidade, retencao e responsavel por tratamento.

## Controles

- `.env` para secrets, nunca hardcoded.
- `OutputGuardrail` para mascarar email, telefone e CPF.
- Logs sem payload sensivel.
- DVC para lineage de datasets.
- Revisao humana antes de expor outputs em demo publica.

## Pendencias com dados reais

- Identificar campos pessoais no dataset da empresa.
- Definir base legal e tempo de retencao.
- Validar se ha necessidade de RIPD.
- Documentar solicitacoes de titulares e processo de exclusao.

# Casos de Teste Funcionais — Projeto Atlas

Documento gerado a partir do prompt `prompt.md`, executado por um agente de IA (Claude, via Claude Code) sobre o código-fonte do repositório.

## 1. Identificação

| Campo | Valor |
|---|---|
| Sistema | Projeto Atlas — Gestão de Atendimentos Prioritários |
| Versão do documento | 1.0 |
| Data da análise | 2026-08-13 |
| Branch analisada | `main` |
| Hash do commit analisado | `9e32c5e` |
| Responsável pela especificação | A definir |
| Tipo de teste | Funcional, caixa-preta, manual |
| Status do documento | Especificação concluída, pronta para execução manual |

## 2. Objetivo do documento

Especificar casos de teste funcionais rastreáveis para as regras de negócio e contratos de API do Projeto Atlas, para apoio à disciplina de pós-graduação sobre geração inteligente de casos de teste funcionais com IA. Este documento representa **planejamento e especificação**; não representa execução de testes.

## 3. Fontes de evidência

Arquivos efetivamente analisados para a extração de requisitos, regras e contratos:

- `README.md`
- `requirements.txt`
- `app/main.py`
- `app/database.py`
- `app/models.py`
- `app/schemas.py`
- `app/enums.py`
- `app/exceptions.py`
- `app/routers/health.py`
- `app/routers/requests.py`
- `app/services/request_service.py`

Uma exploração controlada da API em execução local (`GET /health`, `POST /requests`, `GET /requests`, `PATCH /requests/{id}/status`, `GET /requests/{id}/history`) foi realizada apenas para confirmar contratos observáveis (por exemplo, o formato dos campos `created_at`/`updated_at` na resposta). Essa exploração não constitui execução formal dos casos de teste abaixo.

## 4. Escopo

- disponibilidade da API (`GET /health`)
- criação de solicitações, normalização de dados e validações de entrada
- cálculo automático de prioridade e status inicial
- duplicidade de solicitações ativas
- consulta por identificador, listagem, filtros e ordenação
- atualização de status, transições de status e cancelamento
- registro e consulta de histórico
- persistência SQLite observável via API
- contratos JSON, respostas HTTP e mensagens de erro
- tratamento de identificadores inexistentes
- fluxos positivos, negativos, valores-limite e transições de estado

## 5. Fora do escopo

- desempenho, carga, estresse e escalabilidade
- segurança ofensiva, testes de invasão e análise de vulnerabilidades
- autenticação e autorização (não implementadas no código analisado)
- automação de testes, testes unitários, cobertura de código, análise estática e mutação
- interface gráfica (inexistente) e acessibilidade
- implantação em produção, compatibilidade entre navegadores e monitoramento de infraestrutura

## 6. Estratégia de projeto de testes

Os casos foram projetados por combinação das seguintes técnicas de caixa-preta, informadas individualmente em cada caso: particionamento de equivalência, análise de valor-limite, tabela de decisão, transição de estados, teste baseado em caso de uso, teste de fluxo alternativo, teste negativo, teste de contrato de API, combinação de condições e error guessing fundamentado no código lido.

A priorização segue análise de risco (impacto sobre o cidadão/atendimento, criticidade da regra, risco de duplicidade, de classificação incorreta de prioridade, de corrupção de dados e de perda de rastreabilidade), classificada em Crítica, Alta, Média ou Baixa. Combinações representativas foram selecionadas para os campos numéricos e de texto, evitando explosão combinatória: valor imediatamente abaixo do mínimo, valor mínimo, valor nominal, valor máximo e valor imediatamente acima do máximo, quando aplicável a cada regra.

## 7. Premissas e dependências

- A aplicação é executada localmente via `uvicorn app.main:app`, com o banco SQLite definido em `DATABASE_URL` (padrão `sqlite:///./data/atlas.db`).
- Cada caso pressupõe um estado de dados mínimo, descrito em suas pré-condições; quando um caso depende de uma solicitação previamente criada, essa dependência é explícita e não presume outro caso específico como origem.
- Datas relativas ("data atual", "ontem", "data futura") devem ser calculadas em relação à data em que os testes forem efetivamente executados.
- O documento do cidadão é tratado exclusivamente como identificador numérico de 11 dígitos; o código não valida dígitos verificadores de CPF, portanto os dados de teste são descritos como "documento fictício", nunca como "CPF válido".

## 8. Catálogo de dados de teste

| Id | Descrição | Valor | Justificativa |
|---|---|---|---|
| DT001 | Documento fictício sem máscara (11 dígitos) | `12345678901` | Valor nominal válido para citizen_document após normalização. |
| DT002 | Documento fictício com máscara | `123.456.789-01` | Mesmo documento de DT001, com pontuação, para validar a normalização (RN001). |
| DT003 | Documento fictício com 10 dígitos | `1234567890` | Imediatamente abaixo do limite exigido por RN002. |
| DT004 | Documento fictício com 12 dígitos | `123456789012` | Imediatamente acima do limite exigido por RN002. |
| DT005 | Nome de serviço válido | `Poda de árvore` | Valor nominal dentro da faixa de 3 a 100 caracteres (RN004). |
| DT006 | Nome de serviço com espaços nas extremidades | `  Poda de árvore  ` | Usado para validar a normalização por remoção de espaços (RN003). |
| DT007 | Nome de serviço com 2 caracteres | `Po` | Imediatamente abaixo do mínimo de RN004. |
| DT008 | Nome de serviço com 3 caracteres | `Poa` | Valor mínimo válido de RN004. |
| DT009 | Nome de serviço com 100 caracteres | `SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS...` | Valor máximo válido de RN004. |
| DT010 | Nome de serviço com 101 caracteres | `SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS...` | Imediatamente acima do máximo de RN004. |
| DT011 | Descrição válida | `Árvore com galhos comprometendo a rede elétrica da rua.` | Valor nominal dentro da faixa de 10 a 500 caracteres (RN005). |
| DT012 | Descrição com 9 caracteres | `123456789` | Imediatamente abaixo do mínimo de RN005. |
| DT013 | Descrição com 10 caracteres | `1234567890` | Valor mínimo válido de RN005. |
| DT014 | Descrição com 500 caracteres | `DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD...` | Valor máximo válido de RN005. |
| DT015 | Descrição com 501 caracteres | `DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD...` | Imediatamente acima do máximo de RN005. |
| DT016 | Motivo de cancelamento com 9 caracteres | `123456789` | Imediatamente abaixo do mínimo de RN021. |
| DT017 | Motivo de cancelamento com 10 caracteres | `1234567890` | Valor mínimo válido de RN021. |
| DT018 | Data futura (prazo válido) | `2026-12-01` | Valor nominal válido para due_date (RN008). |
| DT019 | Data atual (hoje, na data da análise) | `2026-08-13` | Valor de fronteira: due_date igual à data atual (RN008). |
| DT020 | Data passada (ontem em relação à análise) | `2026-08-12` | Imediatamente abaixo do limite de RN008. |

## 9. Casos de teste

Total de 86 casos, numerados sequencialmente de `CT001` a `CT086`, agrupados por funcionalidade.

## 9.1. Disponibilidade

### CT001 — Verificar disponibilidade da API

| Campo | Informação |
|---|---|
| Funcionalidade | Disponibilidade |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste de contrato de API |
| Requisitos cobertos | RF001, API006 |
| Evidência no repositório | `app/routers/health.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Confirmar que o endpoint de health check responde com sucesso e com o corpo esperado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /health`. | A API responde com HTTP `200`. |
| 2 | Examinar o corpo da resposta. | O corpo é exatamente `{"status": "ok"}`. |

#### Pós-condições

- Nenhum estado é alterado; o endpoint não possui efeitos colaterais.

#### Observações

Nenhuma.

## 9.2. Criação

### CT002 — Criar solicitação com dados válidos e prioridade crítica

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Crítica |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Particionamento de equivalência |
| Requisitos cobertos | RF002, RN009, RN010, RN014, RN022, API001 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py`, `app/models.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma solicitação com dados válidos é criada com status inicial, prioridade calculada e histórico inicial corretos.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT001 (12345678901) | Documento fictício com 11 dígitos |
| service_name | DT005 (Poda de árvore) | Valor válido |
| description | DT011 | Comprimento válido |
| impact | 4 | Combinação que resulta em CRITICAL |
| urgency | 5 | Combinação que resulta em CRITICAL |
| due_date | DT018 (2026-12-01) | Prazo futuro válido |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com o corpo definido. | A API responde com HTTP `201`. |
| 2 | Examinar o corpo da resposta. | A resposta contém `id`, documento normalizado, dados enviados, `priority: CRITICAL`, `status: OPEN` e os campos `created_at`/`updated_at`. |
| 3 | Consultar `GET /requests/{id}` com o identificador retornado. | A solicitação é recuperada com os mesmos dados persistidos. |
| 4 | Consultar `GET /requests/{id}/history`. | O histórico contém um registro `REQUEST_CREATED` com `new_status: OPEN`. |

#### Pós-condições

- A solicitação permanece persistida e pode ser reutilizada como pré-condição de outros casos, quando a massa permitir.

#### Observações

Nenhuma.

### CT003 — Normalizar documento do cidadão informado com máscara

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Error guessing fundamentado |
| Requisitos cobertos | RF002, RN001 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um documento informado com pontuação é normalizado (apenas dígitos) antes da validação e da persistência.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT002 (123.456.789-01) | Documento com máscara, equivalente a DT001 após normalização |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `citizen_document = "123.456.789-01"` e demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `citizen_document` na resposta. | O valor retornado é `12345678901`, sem pontuação. |

#### Pós-condições

- A solicitação persistida referencia o documento já normalizado.

#### Observações

Nenhuma.

### CT004 — Rejeitar documento com 10 dígitos (abaixo do mínimo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN002, API003 |
| Evidência no repositório | `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um documento normalizado com menos de 11 dígitos é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT003 (1234567890) | Imediatamente abaixo do limite de RN002 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `citizen_document = "1234567890"` e demais campos válidos. | A API responde com HTTP `422` e `detail` descrevendo a exigência de 11 dígitos. |
| 2 | Consultar `GET /requests`. | Nenhuma solicitação correspondente foi persistida. |

#### Pós-condições

- Nenhum registro é criado; nenhum histórico é gerado.

#### Observações

Nenhuma.

### CT005 — Aceitar documento com exatamente 11 dígitos

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN002 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um documento normalizado com exatamente 11 dígitos é aceito.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT001 (12345678901) | Valor mínimo e máximo exigido por RN002 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `citizen_document = "12345678901"` e demais campos válidos. | A API responde com HTTP `201`. |

#### Pós-condições

- A solicitação é persistida normalmente.

#### Observações

Nenhuma.

### CT006 — Rejeitar documento com 12 dígitos (acima do máximo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN002, API003 |
| Evidência no repositório | `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um documento normalizado com mais de 11 dígitos é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT004 (123456789012) | Imediatamente acima do limite de RN002 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `citizen_document = "123456789012"` e demais campos válidos. | A API responde com HTTP `422` e `detail` descrevendo a exigência de 11 dígitos. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT007 — Rejeitar documento vazio

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF002, RN002, API003 |
| Evidência no repositório | `app/services/request_service.py`, `app/schemas.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um documento vazio (string presente, porém sem conteúdo numérico) é rejeitado pela regra de negócio.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | "" | Campo presente, porém sem dígitos, para diferenciar validação de schema de regra de negócio |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `citizen_document = ""` e demais campos válidos. | A API responde com HTTP `422`, com `detail` em formato de texto (regra de negócio RN002), pois o Pydantic aceita `str` vazia como presente. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

O schema `ServiceRequestCreate` (app/schemas.py) apenas exige a presença do campo; o comprimento é validado em `_validate_creation_data` (app/services/request_service.py).

### CT008 — Rejeitar criação com citizen_document omitido do corpo

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF002, VAL001, API007 |
| Evidência no repositório | `app/schemas.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a ausência de um campo obrigatório é rejeitada antes de alcançar a camada de serviço.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | (omitido) | Campo obrigatório ausente do corpo JSON |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` sem o campo `citizen_document`. | A API responde com HTTP `422`, com `detail` em formato de lista estruturada (erro de validação do Pydantic/FastAPI), distinto do formato de texto usado pelas regras de negócio. |

#### Pós-condições

- Nenhum registro é criado; a camada de serviço não é executada.

#### Observações

Confirma a diferença de contrato entre validação automática de schema (VAL001/API007) e validação de regra de negócio (API003).

### CT009 — Rejeitar nome de serviço vazio

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF002, RN004, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um nome de serviço vazio é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| service_name | "" | Valor vazio, fora da faixa de 3 a 100 caracteres |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `service_name = ""` e demais campos válidos. | A API responde com HTTP `422` e `detail` informando que o nome do serviço não pode ser vazio. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT010 — Rejeitar nome de serviço com 2 caracteres (abaixo do mínimo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN004, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um nome de serviço com comprimento imediatamente abaixo do mínimo é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| service_name | DT007 (Po) | Imediatamente abaixo do mínimo de RN004 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `service_name = "Po"` e demais campos válidos. | A API responde com HTTP `422` e `detail` informando os limites de 3 a 100 caracteres. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT011 — Aceitar nome de serviço com exatamente 3 caracteres

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN004 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um nome de serviço no limite mínimo de RN004 é aceito.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| service_name | DT008 (Poa) | Valor mínimo válido de RN004 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `service_name = "Poa"` e demais campos válidos. | A API responde com HTTP `201`. |

#### Pós-condições

- A solicitação é persistida normalmente.

#### Observações

Nenhuma.

### CT012 — Aceitar nome de serviço com exatamente 100 caracteres

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN004 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um nome de serviço no limite máximo de RN004 é aceito.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| service_name | DT009 (100 caracteres) | Valor máximo válido de RN004 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `service_name` de 100 caracteres e demais campos válidos. | A API responde com HTTP `201`. |

#### Pós-condições

- A solicitação é persistida normalmente.

#### Observações

Nenhuma.

### CT013 — Rejeitar nome de serviço com 101 caracteres (acima do máximo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN004, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um nome de serviço imediatamente acima do máximo de RN004 é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| service_name | DT010 (101 caracteres) | Imediatamente acima do máximo de RN004 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `service_name` de 101 caracteres e demais campos válidos. | A API responde com HTTP `422` e `detail` informando os limites de 3 a 100 caracteres. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT014 — Normalizar espaços nas extremidades do nome do serviço

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Error guessing fundamentado |
| Requisitos cobertos | RF002, RN003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se espaços nas extremidades do nome do serviço são removidos antes da persistência.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| service_name | DT006 ("  Poda de árvore  ") | Valor com espaços nas extremidades, equivalente a DT005 após normalização |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `service_name = "  Poda de árvore  "` e demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `service_name` na resposta. | O valor retornado é `Poda de árvore`, sem espaços nas extremidades. |

#### Pós-condições

- A solicitação persistida referencia o nome já normalizado.

#### Observações

Nenhuma.

### CT015 — Rejeitar descrição com 9 caracteres (abaixo do mínimo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN005, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma descrição imediatamente abaixo do mínimo de RN005 é rejeitada.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| description | DT012 (9 caracteres) | Imediatamente abaixo do mínimo de RN005 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `description` de 9 caracteres e demais campos válidos. | A API responde com HTTP `422` e `detail` informando os limites de 10 a 500 caracteres. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT016 — Aceitar descrição com exatamente 10 caracteres

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN005 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma descrição no limite mínimo de RN005 é aceita.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| description | DT013 (10 caracteres) | Valor mínimo válido de RN005 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `description` de 10 caracteres e demais campos válidos. | A API responde com HTTP `201`. |

#### Pós-condições

- A solicitação é persistida normalmente.

#### Observações

Nenhuma.

### CT017 — Aceitar descrição com exatamente 500 caracteres

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN005 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma descrição no limite máximo de RN005 é aceita.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| description | DT014 (500 caracteres) | Valor máximo válido de RN005 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `description` de 500 caracteres e demais campos válidos. | A API responde com HTTP `201`. |

#### Pós-condições

- A solicitação é persistida normalmente.

#### Observações

Nenhuma.

### CT018 — Rejeitar descrição com 501 caracteres (acima do máximo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN005, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma descrição imediatamente acima do máximo de RN005 é rejeitada.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| description | DT015 (501 caracteres) | Imediatamente acima do máximo de RN005 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `description` de 501 caracteres e demais campos válidos. | A API responde com HTTP `422` e `detail` informando os limites de 10 a 500 caracteres. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT019 — Rejeitar impacto igual a 0 (abaixo do mínimo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN006, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um impacto imediatamente abaixo do mínimo de RN006 é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 0 | Imediatamente abaixo do mínimo de RN006 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 0` e demais campos válidos. | A API responde com HTTP `422` e `detail` informando o intervalo de 1 a 5. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT020 — Aceitar impacto igual a 1 (mínimo válido)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN006 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se o valor mínimo válido de impacto é aceito.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 1 | Valor mínimo válido de RN006 |
| urgency | 1 | Valor válido, resultando em soma mínima (LOW) |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 1` e demais campos válidos. | A API responde com HTTP `201`. |

#### Pós-condições

- A solicitação é persistida normalmente.

#### Observações

Nenhuma.

### CT021 — Aceitar impacto igual a 5 (máximo válido)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN006 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se o valor máximo válido de impacto é aceito.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 5 | Valor máximo válido de RN006 |
| urgency | 5 | Valor válido, resultando em soma máxima (CRITICAL) |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 5` e demais campos válidos. | A API responde com HTTP `201`. |

#### Pós-condições

- A solicitação é persistida normalmente.

#### Observações

Nenhuma.

### CT022 — Rejeitar impacto igual a 6 (acima do máximo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN006, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um impacto imediatamente acima do máximo de RN006 é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 6 | Imediatamente acima do máximo de RN006 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 6` e demais campos válidos. | A API responde com HTTP `422` e `detail` informando o intervalo de 1 a 5. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT023 — Rejeitar urgência igual a 0 (abaixo do mínimo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN007, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma urgência imediatamente abaixo do mínimo de RN007 é rejeitada.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| urgency | 0 | Imediatamente abaixo do mínimo de RN007 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `urgency = 0` e demais campos válidos. | A API responde com HTTP `422` e `detail` informando o intervalo de 1 a 5. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT024 — Rejeitar urgência igual a 6 (acima do máximo)

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN007, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma urgência imediatamente acima do máximo de RN007 é rejeitada.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| urgency | 6 | Imediatamente acima do máximo de RN007 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `urgency = 6` e demais campos válidos. | A API responde com HTTP `422` e `detail` informando o intervalo de 1 a 5. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT025 — Rejeitar prazo (due_date) no passado

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN008, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um prazo anterior à data atual é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| due_date | DT020 (dia anterior à data da análise) | Imediatamente abaixo do limite de RN008 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `due_date` no passado e demais campos válidos. | A API responde com HTTP `422` e `detail` informando que o prazo não pode estar no passado. |

#### Pós-condições

- Nenhum registro é criado.

#### Observações

Nenhuma.

### CT026 — Aceitar prazo (due_date) igual à data atual

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN008 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um prazo igual à data atual (limite da regra RN008) é aceito.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| due_date | DT019 (data da análise) | Valor de fronteira aceito por RN008 (a regra rejeita apenas datas estritamente anteriores) |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `due_date` igual à data atual e demais campos válidos. | A API responde com HTTP `201`. |

#### Pós-condições

- A solicitação é persistida normalmente.

#### Observações

Nenhuma.

### CT027 — Rejeitar due_date com formato inválido

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Média |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF002, VAL002, API007 |
| Evidência no repositório | `app/schemas.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um valor de data em formato não reconhecido é rejeitado antes da camada de serviço.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| due_date | "31/12/2026" | Formato incompatível com ISO 8601, esperado pelo Pydantic |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `due_date = "31/12/2026"` e demais campos válidos. | A API responde com HTTP `422`, com `detail` em formato de lista estruturada (erro de validação de tipo do Pydantic). |

#### Pós-condições

- Nenhum registro é criado; a camada de serviço não é executada.

#### Observações

Nenhuma.

### CT028 — Garantir status inicial OPEN independentemente da entrada

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste de contrato de API |
| Requisitos cobertos | RF002, RN009 |
| Evidência no repositório | `app/services/request_service.py`, `app/schemas.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se toda solicitação criada recebe status inicial OPEN, uma vez que o schema de criação não expõe o campo status.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| status | (não enviado; o schema `ServiceRequestCreate` não possui este campo) | Confirma que o status não pode ser informado na criação |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com um corpo válido, sem o campo `status`. | A API responde com HTTP `201` com `status: OPEN` na resposta. |

#### Pós-condições

- A solicitação é persistida com status OPEN.

#### Observações

Nenhuma.

### CT029 — Ignorar campo priority informado no corpo da requisição

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Fluxo alternativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste de fluxo alternativo |
| Requisitos cobertos | RF002, RN010 |
| Evidência no repositório | `app/schemas.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um valor de priority enviado pelo cliente é ignorado, mantendo o cálculo automático do sistema.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| priority | "LOW" (campo extra, não previsto no schema) | Tentativa de forçar uma prioridade divergente da calculada |
| impact | 5 | Combinação que resulta em CRITICAL |
| urgency | 5 | Combinação que resulta em CRITICAL |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` incluindo `"priority": "LOW"` junto aos demais campos válidos (impact=5, urgency=5). | A API responde com HTTP `201`. |
| 2 | Examinar o campo `priority` na resposta. | O valor retornado é `CRITICAL`, calculado pelo sistema, e não `LOW`. |

#### Pós-condições

- A solicitação é persistida com a prioridade calculada, não com o valor informado.

#### Observações

O schema `ServiceRequestCreate` (app/schemas.py) não declara o campo `priority`; por padrão, o Pydantic v2 ignora campos extras não declarados.

### CT030 — Ignorar campo status informado no corpo da requisição de criação

| Campo | Informação |
|---|---|
| Funcionalidade | Criação |
| Prioridade | Alta |
| Tipo | Fluxo alternativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste de fluxo alternativo |
| Requisitos cobertos | RF002, RN009 |
| Evidência no repositório | `app/schemas.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um valor de status enviado pelo cliente na criação é ignorado, mantendo o status inicial OPEN.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| status | "RESOLVED" (campo extra, não previsto no schema de criação) | Tentativa de forçar um status inicial diferente de OPEN |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` incluindo `"status": "RESOLVED"` junto aos demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `status` na resposta. | O valor retornado é `OPEN`, e não `RESOLVED`. |

#### Pós-condições

- A solicitação é persistida com status OPEN.

#### Observações

Nenhuma.

## 9.3. Prioridade

### CT031 — Calcular prioridade LOW para impacto=1 e urgência=1

| Campo | Informação |
|---|---|
| Funcionalidade | Prioridade |
| Prioridade | Crítica |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN010, RN011, RN012, RN013, RN014 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a combinação de impacto e urgência informada resulta na prioridade LOW, validando o limite inferior da faixa LOW (soma = 2).

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 1 | Valor definido para atingir a soma de fronteira |
| urgency | 1 | Valor definido para atingir a soma de fronteira |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 1` e `urgency = 1`, demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `priority` na resposta. | O valor retornado é `LOW`. |

#### Pós-condições

- A solicitação é persistida com a prioridade calculada.

#### Observações

Nenhuma.

### CT032 — Calcular prioridade LOW para impacto=1 e urgência=2

| Campo | Informação |
|---|---|
| Funcionalidade | Prioridade |
| Prioridade | Crítica |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN010, RN011, RN012, RN013, RN014 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a combinação de impacto e urgência informada resulta na prioridade LOW, validando o limite superior da faixa LOW (soma = 3).

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 1 | Valor definido para atingir a soma de fronteira |
| urgency | 2 | Valor definido para atingir a soma de fronteira |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 1` e `urgency = 2`, demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `priority` na resposta. | O valor retornado é `LOW`. |

#### Pós-condições

- A solicitação é persistida com a prioridade calculada.

#### Observações

Nenhuma.

### CT033 — Calcular prioridade MEDIUM para impacto=2 e urgência=2

| Campo | Informação |
|---|---|
| Funcionalidade | Prioridade |
| Prioridade | Crítica |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN010, RN011, RN012, RN013, RN014 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a combinação de impacto e urgência informada resulta na prioridade MEDIUM, validando o limite inferior da faixa MEDIUM (soma = 4).

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 2 | Valor definido para atingir a soma de fronteira |
| urgency | 2 | Valor definido para atingir a soma de fronteira |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 2` e `urgency = 2`, demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `priority` na resposta. | O valor retornado é `MEDIUM`. |

#### Pós-condições

- A solicitação é persistida com a prioridade calculada.

#### Observações

Nenhuma.

### CT034 — Calcular prioridade MEDIUM para impacto=3 e urgência=3

| Campo | Informação |
|---|---|
| Funcionalidade | Prioridade |
| Prioridade | Crítica |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN010, RN011, RN012, RN013, RN014 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a combinação de impacto e urgência informada resulta na prioridade MEDIUM, validando o limite superior da faixa MEDIUM (soma = 6).

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 3 | Valor definido para atingir a soma de fronteira |
| urgency | 3 | Valor definido para atingir a soma de fronteira |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 3` e `urgency = 3`, demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `priority` na resposta. | O valor retornado é `MEDIUM`. |

#### Pós-condições

- A solicitação é persistida com a prioridade calculada.

#### Observações

Nenhuma.

### CT035 — Calcular prioridade HIGH para impacto=3 e urgência=4

| Campo | Informação |
|---|---|
| Funcionalidade | Prioridade |
| Prioridade | Crítica |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN010, RN011, RN012, RN013, RN014 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a combinação de impacto e urgência informada resulta na prioridade HIGH, validando o limite inferior da faixa HIGH (soma = 7).

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 3 | Valor definido para atingir a soma de fronteira |
| urgency | 4 | Valor definido para atingir a soma de fronteira |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 3` e `urgency = 4`, demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `priority` na resposta. | O valor retornado é `HIGH`. |

#### Pós-condições

- A solicitação é persistida com a prioridade calculada.

#### Observações

Nenhuma.

### CT036 — Calcular prioridade HIGH para impacto=4 e urgência=4

| Campo | Informação |
|---|---|
| Funcionalidade | Prioridade |
| Prioridade | Crítica |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN010, RN011, RN012, RN013, RN014 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a combinação de impacto e urgência informada resulta na prioridade HIGH, validando o limite superior da faixa HIGH (soma = 8).

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 4 | Valor definido para atingir a soma de fronteira |
| urgency | 4 | Valor definido para atingir a soma de fronteira |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 4` e `urgency = 4`, demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `priority` na resposta. | O valor retornado é `HIGH`. |

#### Pós-condições

- A solicitação é persistida com a prioridade calculada.

#### Observações

Nenhuma.

### CT037 — Calcular prioridade CRITICAL para impacto=4 e urgência=5

| Campo | Informação |
|---|---|
| Funcionalidade | Prioridade |
| Prioridade | Crítica |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN010, RN011, RN012, RN013, RN014 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a combinação de impacto e urgência informada resulta na prioridade CRITICAL, validando o limite inferior da faixa CRITICAL (soma = 9).

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 4 | Valor definido para atingir a soma de fronteira |
| urgency | 5 | Valor definido para atingir a soma de fronteira |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 4` e `urgency = 5`, demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `priority` na resposta. | O valor retornado é `CRITICAL`. |

#### Pós-condições

- A solicitação é persistida com a prioridade calculada.

#### Observações

Nenhuma.

### CT038 — Calcular prioridade CRITICAL para impacto=5 e urgência=5

| Campo | Informação |
|---|---|
| Funcionalidade | Prioridade |
| Prioridade | Crítica |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF002, RN010, RN011, RN012, RN013, RN014 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a combinação de impacto e urgência informada resulta na prioridade CRITICAL, validando o limite superior absoluto (soma = 10).

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| impact | 5 | Valor definido para atingir a soma de fronteira |
| urgency | 5 | Valor definido para atingir a soma de fronteira |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com `impact = 5` e `urgency = 5`, demais campos válidos. | A API responde com HTTP `201`. |
| 2 | Examinar o campo `priority` na resposta. | O valor retornado é `CRITICAL`. |

#### Pós-condições

- A solicitação é persistida com a prioridade calculada.

#### Observações

Nenhuma.

## 9.4. Duplicidade

### CT039 — Bloquear duplicidade quando a solicitação existente está OPEN

| Campo | Informação |
|---|---|
| Funcionalidade | Duplicidade |
| Prioridade | Crítica |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF002, RN015, API002 |
| Evidência no repositório | `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma segunda solicitação do mesmo cidadão para o mesmo serviço é bloqueada enquanto a primeira está OPEN.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação previamente criada, com status OPEN, para o documento e serviço utilizados.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT001 (12345678901) | Mesmo documento da solicitação existente |
| service_name | DT005 (Poda de árvore) | Mesmo serviço da solicitação existente |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Criar uma solicitação com `citizen_document = "12345678901"` e `service_name = "Poda de árvore"`. | A API responde com HTTP `201` e status `OPEN`. |
| 2 | Enviar novamente `POST /requests` com o mesmo documento e serviço. | A API responde com HTTP `409` e `detail` informando a duplicidade ativa. |

#### Pós-condições

- Apenas a primeira solicitação permanece persistida; a segunda tentativa não gera registro nem histórico.

#### Observações

Nenhuma.

### CT040 — Bloquear duplicidade quando a solicitação existente está IN_ANALYSIS

| Campo | Informação |
|---|---|
| Funcionalidade | Duplicidade |
| Prioridade | Crítica |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF002, RN015, API002 |
| Evidência no repositório | `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma segunda solicitação do mesmo cidadão para o mesmo serviço é bloqueada enquanto a primeira está IN_ANALYSIS.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação previamente criada e transicionada para IN_ANALYSIS, para o documento e serviço utilizados.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT001 (12345678901) | Mesmo documento da solicitação existente |
| service_name | DT005 (Poda de árvore) | Mesmo serviço da solicitação existente |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Criar uma solicitação e transicioná-la para `IN_ANALYSIS` via `PATCH /requests/{id}/status`. | A solicitação passa a ter `status: IN_ANALYSIS`. |
| 2 | Enviar `POST /requests` com o mesmo documento e serviço. | A API responde com HTTP `409` e `detail` informando a duplicidade ativa. |

#### Pós-condições

- Nenhuma nova solicitação é criada.

#### Observações

Nenhuma.

### CT041 — Permitir nova solicitação após a anterior estar RESOLVED

| Campo | Informação |
|---|---|
| Funcionalidade | Duplicidade |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF002, RN017 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma nova solicitação do mesmo cidadão e serviço é permitida quando a anterior está RESOLVED.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação previamente criada, transicionada até o status RESOLVED, para o documento e serviço utilizados.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT001 (12345678901) | Mesmo documento da solicitação anterior |
| service_name | DT005 (Poda de árvore) | Mesmo serviço da solicitação anterior |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Levar uma solicitação existente até o status `RESOLVED` (`OPEN` → `IN_ANALYSIS` → `RESOLVED`). | A solicitação atinge `status: RESOLVED`. |
| 2 | Enviar `POST /requests` com o mesmo documento e serviço. | A API responde com HTTP `201`, criando uma nova solicitação independente. |

#### Pós-condições

- Duas solicitações distintas passam a existir para o mesmo documento e serviço: uma RESOLVED e uma nova OPEN.

#### Observações

Nenhuma.

### CT042 — Permitir nova solicitação após a anterior estar CANCELED

| Campo | Informação |
|---|---|
| Funcionalidade | Duplicidade |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF002, RN017 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma nova solicitação do mesmo cidadão e serviço é permitida quando a anterior está CANCELED.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação previamente criada e cancelada (com motivo válido) para o documento e serviço utilizados.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT001 (12345678901) | Mesmo documento da solicitação anterior |
| service_name | DT005 (Poda de árvore) | Mesmo serviço da solicitação anterior |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Cancelar uma solicitação existente com motivo válido (`OPEN` → `CANCELED`). | A solicitação atinge `status: CANCELED`. |
| 2 | Enviar `POST /requests` com o mesmo documento e serviço. | A API responde com HTTP `201`, criando uma nova solicitação independente. |

#### Pós-condições

- Duas solicitações distintas passam a existir para o mesmo documento e serviço: uma CANCELED e uma nova OPEN.

#### Observações

Nenhuma.

### CT043 — Bloquear duplicidade ignorando maiúsculas/minúsculas e espaços no nome do serviço

| Campo | Informação |
|---|---|
| Funcionalidade | Duplicidade |
| Prioridade | Alta |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF002, RN016, API002 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a comparação de duplicidade considera equivalentes nomes de serviço com diferenças apenas de capitalização e espaçamento.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação ativa com service_name = "Poda de árvore" para o documento utilizado.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT001 (12345678901) | Mesmo documento da solicitação existente |
| service_name | "  PODA DE ÁRVORE  " | Mesmo serviço, com capitalização e espaços diferentes |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Criar uma solicitação com `service_name = "Poda de árvore"`. | A API responde com HTTP `201`. |
| 2 | Enviar `POST /requests` com o mesmo documento e `service_name = "  PODA DE ÁRVORE  "`. | A API responde com HTTP `409`, pois a comparação normaliza caixa e espaços antes de comparar. |

#### Pós-condições

- Nenhuma nova solicitação é criada.

#### Observações

Nenhuma.

### CT044 — Permitir solicitações do mesmo cidadão para serviços diferentes

| Campo | Informação |
|---|---|
| Funcionalidade | Duplicidade |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF002, RN015 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se solicitações ativas simultâneas são permitidas quando o serviço é diferente, mesmo para o mesmo cidadão.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT001 (12345678901) | Mesmo cidadão em ambas as solicitações |
| service_name | "Poda de árvore" e "Reparo de iluminação pública" | Serviços diferentes |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Criar uma solicitação com `service_name = "Poda de árvore"`. | A API responde com HTTP `201`. |
| 2 | Criar uma segunda solicitação com o mesmo documento e `service_name = "Reparo de iluminação pública"`. | A API responde com HTTP `201`, sem bloqueio de duplicidade. |

#### Pós-condições

- Duas solicitações ativas coexistem para o mesmo cidadão, em serviços distintos.

#### Observações

Nenhuma.

### CT045 — Permitir solicitações do mesmo serviço para cidadãos diferentes

| Campo | Informação |
|---|---|
| Funcionalidade | Duplicidade |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF002, RN015 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se solicitações ativas simultâneas são permitidas quando o cidadão é diferente, mesmo para o mesmo serviço.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | 12345678901 e 98765432100 | Cidadãos diferentes |
| service_name | DT005 (Poda de árvore) | Mesmo serviço em ambas as solicitações |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Criar uma solicitação com `citizen_document = "12345678901"` e `service_name = "Poda de árvore"`. | A API responde com HTTP `201`. |
| 2 | Criar uma segunda solicitação com `citizen_document = "98765432100"` e o mesmo `service_name`. | A API responde com HTTP `201`, sem bloqueio de duplicidade. |

#### Pós-condições

- Duas solicitações ativas coexistem para o mesmo serviço, com cidadãos distintos.

#### Observações

Nenhuma.

### CT046 — Bloquear duplicidade comparando documentos normalizados com e sem máscara

| Campo | Informação |
|---|---|
| Funcionalidade | Duplicidade |
| Prioridade | Alta |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF002, RN001, RN015, API002 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se duas solicitações para o mesmo cidadão são reconhecidas como duplicidade mesmo quando o documento é informado de formas diferentes (com e sem máscara).

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação ativa criada com o documento sem máscara (DT001), para o serviço utilizado.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT002 (123.456.789-01) | Mesmo cidadão de DT001, informado com máscara |
| service_name | DT005 (Poda de árvore) | Mesmo serviço da solicitação existente |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Criar uma solicitação com `citizen_document = "12345678901"` (sem máscara). | A API responde com HTTP `201`. |
| 2 | Enviar `POST /requests` com `citizen_document = "123.456.789-01"` (com máscara) e o mesmo serviço. | A API responde com HTTP `409`, pois ambos os documentos são normalizados para o mesmo valor antes da comparação. |

#### Pós-condições

- Nenhuma nova solicitação é criada.

#### Observações

Nenhuma.

## 9.5. Consulta

### CT047 — Consultar solicitação existente pelo identificador

| Campo | Informação |
|---|---|
| Funcionalidade | Consulta |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF003 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma solicitação existente é corretamente recuperada pelo seu identificador.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação previamente criada.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| request_id | Identificador retornado na criação | Solicitação existente e persistida |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests/{id}` com um identificador existente. | A API responde com HTTP `200` e o corpo contém os mesmos dados persistidos na criação. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT048 — Retornar 404 ao consultar identificador inexistente

| Campo | Informação |
|---|---|
| Funcionalidade | Consulta |
| Prioridade | Média |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF003, API004 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a consulta de um identificador que não existe retorna erro apropriado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| request_id | 999999 | Identificador numérico plausível, porém não persistido |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests/999999`. | A API responde com HTTP `404` e `detail` informando que a solicitação não foi encontrada. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT049 — Rejeitar identificador de path em formato inválido

| Campo | Informação |
|---|---|
| Funcionalidade | Consulta |
| Prioridade | Baixa |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF003, VAL003, API007 |
| Evidência no repositório | `app/routers/requests.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um identificador não numérico no path é rejeitado pela validação automática de tipo do FastAPI.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| request_id | "abc" | Valor não numérico para um parâmetro de path tipado como inteiro |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests/abc`. | A API responde com HTTP `422`, com `detail` em formato de lista estruturada (erro de validação de tipo do FastAPI), sem executar a camada de serviço. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

## 9.6. Listagem e filtros

### CT050 — Listar todas as solicitações sem filtros

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Particionamento de equivalência |
| Requisitos cobertos | RF004 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a listagem sem filtros retorna todas as solicitações persistidas.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existem duas ou mais solicitações previamente criadas.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests` sem parâmetros de consulta. | A API responde com HTTP `200` e a lista contém todas as solicitações persistidas. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT051 — Listar solicitações quando não há nenhuma persistida

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Baixa |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF004 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a listagem retorna uma lista vazia quando não há solicitações persistidas (caso de contagem zero).

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe nenhuma solicitação persistida na base utilizada para este caso.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests`. | A API responde com HTTP `200` e corpo `[]`. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT052 — Filtrar solicitações por status

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Particionamento de equivalência |
| Requisitos cobertos | RF005 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se o filtro por status retorna apenas solicitações no status informado.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existem solicitações em pelo menos dois status diferentes.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| status | OPEN | Filtra apenas solicitações com este status |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests?status=OPEN`. | A API responde com HTTP `200` e todos os itens retornados possuem `status: OPEN`. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT053 — Filtrar solicitações por prioridade

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Particionamento de equivalência |
| Requisitos cobertos | RF005 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se o filtro por prioridade retorna apenas solicitações com a prioridade informada.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existem solicitações com pelo menos duas prioridades diferentes.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| priority | CRITICAL | Filtra apenas solicitações com esta prioridade |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests?priority=CRITICAL`. | A API responde com HTTP `200` e todos os itens retornados possuem `priority: CRITICAL`. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT054 — Filtrar solicitações por documento do cidadão informado com máscara

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Error guessing fundamentado |
| Requisitos cobertos | RF005, RN001 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se o filtro por documento normaliza o valor informado antes de comparar, assim como na criação.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação persistida com citizen_document = 12345678901.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | DT002 (123.456.789-01) | Documento com máscara, equivalente ao documento persistido |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests?citizen_document=123.456.789-01`. | A API responde com HTTP `200` e a lista contém a solicitação do cidadão `12345678901`. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT055 — Filtrar solicitações por nome do serviço com correspondência exata (ASCII, sem diferenciar caixa)

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Particionamento de equivalência |
| Requisitos cobertos | RF005 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se o filtro por nome do serviço exige o valor completo (correspondência exata, pois `ilike()` é usado sem wildcards `%`) e não diferencia maiúsculas de minúsculas para caracteres ASCII.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação persistida com service_name = "Reparo de rede eletrica" (sem acentuação, para isolar o efeito de caixa do efeito de acentuação).

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| service_name | "REPARO DE REDE ELETRICA" | Mesmo valor, em maiúsculas, sem acentuação |
| service_name (variação negativa) | "reparo" | Trecho parcial: não deve corresponder, pois o filtro não realiza busca parcial |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests?service_name=REPARO%20DE%20REDE%20ELETRICA`. | A API responde com HTTP `200` e a lista contém a solicitação, confirmando correspondência exata e case-insensitive para ASCII. |
| 2 | Enviar `GET /requests?service_name=reparo` (trecho parcial). | A API responde com HTTP `200` e a lista NÃO contém a solicitação, confirmando que o filtro não é uma busca parcial. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT056 — Filtrar solicitações por intervalo de prazo (due_date_from/due_date_to)

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF005 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se o filtro por intervalo de prazo retorna apenas solicitações cujo due_date está dentro do intervalo informado.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existem solicitações com prazos dentro e fora do intervalo utilizado.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| due_date_from | 2026-09-01 | Início do intervalo |
| due_date_to | 2026-09-30 | Fim do intervalo |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests?due_date_from=2026-09-01&due_date_to=2026-09-30`. | A API responde com HTTP `200` e todos os itens retornados possuem `due_date` entre as duas datas informadas, inclusive. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT057 — Combinar múltiplos filtros simultaneamente

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Combinação de condições |
| Requisitos cobertos | RF005 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se múltiplos filtros aplicados simultaneamente restringem o resultado pela intersecção das condições.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existem solicitações com diferentes combinações de status, prioridade e cidadão.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| status | OPEN | Primeiro critério |
| priority | HIGH | Segundo critério |
| citizen_document | 12345678901 | Terceiro critério |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests?status=OPEN&priority=HIGH&citizen_document=12345678901`. | A API responde com HTTP `200` e todos os itens retornados satisfazem simultaneamente os três critérios. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT058 — Rejeitar valor de status fora do enum no filtro de listagem

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Baixa |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF005, VAL003, API007 |
| Evidência no repositório | `app/routers/requests.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um valor de status inválido informado como filtro é rejeitado pela validação automática de enum.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| status | "INVALIDO" | Valor fora dos valores definidos em RequestStatus |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests?status=INVALIDO`. | A API responde com HTTP `422`, com `detail` em formato de lista estruturada (erro de validação de enum do FastAPI). |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT059 — Ordenar resultados por prioridade (CRITICAL antes de HIGH, MEDIUM e LOW)

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF004, RN024 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a listagem ordena os resultados colocando as prioridades mais altas antes das mais baixas.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existem solicitações com as quatro prioridades (LOW, MEDIUM, HIGH, CRITICAL).

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests` sem filtros. | A API responde com HTTP `200` e a ordem dos itens respeita `CRITICAL` → `HIGH` → `MEDIUM` → `LOW`. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT060 — Ordenar por prazo mais próximo dentro da mesma prioridade

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF004, RN024 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se, para solicitações de mesma prioridade, a ordenação secundária é pelo prazo mais próximo.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existem duas ou mais solicitações com a mesma prioridade e prazos diferentes.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests` sem filtros. | A API responde com HTTP `200` e, dentro do mesmo grupo de prioridade, os itens aparecem ordenados por `due_date` crescente. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT061 — Ordenar por data de criação quando prioridade e prazo são iguais

| Campo | Informação |
|---|---|
| Funcionalidade | Listagem e filtros |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF004, RN024 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se, para solicitações de mesma prioridade e mesmo prazo, a ordenação final é pela data de criação.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existem duas ou mais solicitações com a mesma prioridade e o mesmo due_date, criadas em momentos diferentes.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests` sem filtros. | A API responde com HTTP `200` e, dentro do mesmo grupo de prioridade e prazo, os itens aparecem ordenados por `created_at` crescente. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

## 9.7. Atualização de status

### CT062 — Transicionar de OPEN para IN_ANALYSIS

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Crítica |
| Tipo | Transição |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Transição de estados |
| Requisitos cobertos | RF006, RN018, RN022 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a transição permitida OPEN → IN_ANALYSIS é aplicada e registrada no histórico.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | IN_ANALYSIS | Transição permitida a partir de OPEN |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "IN_ANALYSIS"`. | A API responde com HTTP `200` e `status: IN_ANALYSIS` no corpo. |
| 2 | Consultar `GET /requests/{id}/history`. | O histórico contém um novo registro `STATUS_CHANGED` com `previous_status: OPEN` e `new_status: IN_ANALYSIS`. |

#### Pós-condições

- A solicitação permanece persistida com status IN_ANALYSIS.

#### Observações

Nenhuma.

### CT063 — Transicionar de OPEN para CANCELED com motivo válido

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Crítica |
| Tipo | Transição |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Transição de estados |
| Requisitos cobertos | RF006, RN018, RN021, RN022 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a transição permitida OPEN → CANCELED é aplicada quando um motivo válido é informado.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | CANCELED | Transição permitida a partir de OPEN |
| cancellation_reason | DT017 (10 caracteres) | Motivo no limite mínimo válido de RN021 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "CANCELED"` e `cancellation_reason` válido. | A API responde com HTTP `200` e `status: CANCELED` no corpo. |
| 2 | Consultar `GET /requests/{id}/history`. | O histórico contém um registro `STATUS_CHANGED` com `details` igual ao motivo informado. |

#### Pós-condições

- A solicitação permanece persistida com status CANCELED.

#### Observações

Nenhuma.

### CT064 — Rejeitar transição não permitida de OPEN para RESOLVED

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Crítica |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Transição de estados |
| Requisitos cobertos | RF006, RN018, API005 |
| Evidência no repositório | `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a transição direta OPEN → RESOLVED, não prevista nas regras, é rejeitada.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | RESOLVED | Transição não incluída em ALLOWED_TRANSITIONS para o estado OPEN |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "RESOLVED"`. | A API responde com HTTP `422` e `detail` informando que a transição não é permitida. |
| 2 | Consultar `GET /requests/{id}`. | O status permanece OPEN. |

#### Pós-condições

- Nenhum novo registro de histórico é criado.

#### Observações

Nenhuma.

### CT065 — Transicionar de IN_ANALYSIS para RESOLVED

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Crítica |
| Tipo | Transição |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Transição de estados |
| Requisitos cobertos | RF006, RN018, RN022 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a transição permitida IN_ANALYSIS → RESOLVED é aplicada e registrada no histórico.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status IN_ANALYSIS.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | RESOLVED | Transição permitida a partir de IN_ANALYSIS |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "RESOLVED"`. | A API responde com HTTP `200` e `status: RESOLVED` no corpo. |
| 2 | Consultar `GET /requests/{id}/history`. | O histórico contém um registro `STATUS_CHANGED` com `new_status: RESOLVED`. |

#### Pós-condições

- A solicitação permanece persistida com status RESOLVED.

#### Observações

Nenhuma.

### CT066 — Transicionar de IN_ANALYSIS para CANCELED com motivo válido

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Crítica |
| Tipo | Transição |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Transição de estados |
| Requisitos cobertos | RF006, RN018, RN021, RN022 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a transição permitida IN_ANALYSIS → CANCELED é aplicada quando um motivo válido é informado.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status IN_ANALYSIS.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | CANCELED | Transição permitida a partir de IN_ANALYSIS |
| cancellation_reason | "Cidadão solicitou o cancelamento por telefone." | Motivo válido, acima do mínimo |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "CANCELED"` e `cancellation_reason` válido. | A API responde com HTTP `200` e `status: CANCELED` no corpo. |

#### Pós-condições

- A solicitação permanece persistida com status CANCELED.

#### Observações

Nenhuma.

### CT067 — Rejeitar transição não permitida de IN_ANALYSIS para OPEN

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Crítica |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Transição de estados |
| Requisitos cobertos | RF006, RN018, API005 |
| Evidência no repositório | `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a transição regressiva IN_ANALYSIS → OPEN, não prevista nas regras, é rejeitada.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status IN_ANALYSIS.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | OPEN | Transição não incluída em ALLOWED_TRANSITIONS para o estado IN_ANALYSIS |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "OPEN"`. | A API responde com HTTP `422` e `detail` informando que a transição não é permitida. |

#### Pós-condições

- O status permanece IN_ANALYSIS; nenhum novo registro de histórico é criado.

#### Observações

Nenhuma.

### CT068 — Rejeitar qualquer transição a partir de RESOLVED (estado final)

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Crítica |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Transição de estados |
| Requisitos cobertos | RF006, RN019, API005 |
| Evidência no repositório | `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se nenhuma transição de saída é permitida a partir do estado final RESOLVED.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status RESOLVED.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | CANCELED | Qualquer valor de destino, pois RESOLVED não possui transições de saída |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "CANCELED"` para uma solicitação RESOLVED. | A API responde com HTTP `422` e `detail` informando que a transição não é permitida. |

#### Pós-condições

- O status permanece RESOLVED; nenhum novo registro de histórico é criado.

#### Observações

Nenhuma.

### CT069 — Rejeitar qualquer transição a partir de CANCELED (estado final)

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Crítica |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Transição de estados |
| Requisitos cobertos | RF006, RN019, API005 |
| Evidência no repositório | `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se nenhuma transição de saída é permitida a partir do estado final CANCELED.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status CANCELED.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | IN_ANALYSIS | Qualquer valor de destino, pois CANCELED não possui transições de saída |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "IN_ANALYSIS"` para uma solicitação CANCELED. | A API responde com HTTP `422` e `detail` informando que a transição não é permitida. |

#### Pós-condições

- O status permanece CANCELED; nenhum novo registro de histórico é criado.

#### Observações

Nenhuma.

### CT070 — Rejeitar transição para o mesmo status atual

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Alta |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Transição de estados |
| Requisitos cobertos | RF006, RN020, API005 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma tentativa de transicionar para o status já vigente é rejeitada.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | OPEN | Mesmo valor do status atual da solicitação |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "OPEN"` para uma solicitação já OPEN. | A API responde com HTTP `422` e `detail` informando que a solicitação já está nesse status. |

#### Pós-condições

- Nenhum novo registro de histórico é criado.

#### Observações

Nenhuma.

### CT071 — Rejeitar atualização de status de solicitação inexistente

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Média |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF006, API004 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a tentativa de alterar o status de um identificador inexistente retorna erro apropriado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| request_id | 999999 | Identificador não persistido |
| new_status | IN_ANALYSIS | Valor de transição válido em outro contexto |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/999999/status` com `new_status = "IN_ANALYSIS"`. | A API responde com HTTP `404` e `detail` informando que a solicitação não foi encontrada. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT072 — Rejeitar new_status fora do enum RequestStatus

| Campo | Informação |
|---|---|
| Funcionalidade | Atualização de status |
| Prioridade | Baixa |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF006, VAL002, API007 |
| Evidência no repositório | `app/schemas.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um valor de new_status fora dos valores definidos em RequestStatus é rejeitado antes da camada de serviço.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | "FINALIZADO" | Valor fora dos valores definidos em RequestStatus |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "FINALIZADO"`. | A API responde com HTTP `422`, com `detail` em formato de lista estruturada (erro de validação de enum do Pydantic). |

#### Pós-condições

- O status permanece inalterado; a camada de serviço não é executada.

#### Observações

Nenhuma.

## 9.8. Cancelamento

### CT073 — Rejeitar cancelamento sem cancellation_reason

| Campo | Informação |
|---|---|
| Funcionalidade | Cancelamento |
| Prioridade | Alta |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Tabela de decisão |
| Requisitos cobertos | RF006, RN021, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma tentativa de cancelamento sem motivo é rejeitada.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | CANCELED | Transição que exige motivo |
| cancellation_reason | (omitido) | Ausência do motivo exigido por RN021 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `new_status = "CANCELED"`, sem `cancellation_reason`. | A API responde com HTTP `422` e `detail` informando o tamanho mínimo exigido. |

#### Pós-condições

- O status permanece inalterado; nenhum novo registro de histórico é criado.

#### Observações

Nenhuma.

### CT074 — Rejeitar cancellation_reason com 9 caracteres (abaixo do mínimo)

| Campo | Informação |
|---|---|
| Funcionalidade | Cancelamento |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF006, RN021, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um motivo de cancelamento imediatamente abaixo do mínimo de RN021 é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | CANCELED | Transição que exige motivo |
| cancellation_reason | DT016 (9 caracteres) | Imediatamente abaixo do mínimo de RN021 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `cancellation_reason` de 9 caracteres. | A API responde com HTTP `422` e `detail` informando o tamanho mínimo exigido. |

#### Pós-condições

- O status permanece inalterado; nenhum novo registro de histórico é criado.

#### Observações

Nenhuma.

### CT075 — Aceitar cancellation_reason com exatamente 10 caracteres

| Campo | Informação |
|---|---|
| Funcionalidade | Cancelamento |
| Prioridade | Alta |
| Tipo | Limite |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Análise de valor-limite |
| Requisitos cobertos | RF006, RN021 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um motivo de cancelamento no limite mínimo de RN021 é aceito.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | CANCELED | Transição que exige motivo |
| cancellation_reason | DT017 (10 caracteres) | Valor mínimo válido de RN021 |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `cancellation_reason` de exatamente 10 caracteres. | A API responde com HTTP `200` e `status: CANCELED`. |

#### Pós-condições

- A solicitação permanece persistida com status CANCELED.

#### Observações

Nenhuma.

### CT076 — Rejeitar cancellation_reason composto apenas por espaços

| Campo | Informação |
|---|---|
| Funcionalidade | Cancelamento |
| Prioridade | Alta |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Error guessing fundamentado |
| Requisitos cobertos | RF006, RN021, API003 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se um motivo de cancelamento com 12 espaços (comprimento nominal ≥ 10, porém vazio após remoção de espaços) é rejeitado.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | CANCELED | Transição que exige motivo |
| cancellation_reason | "            " (12 espaços) | Comprimento nominal suficiente, mas reduzido a zero caracteres após remoção de espaços nas extremidades |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `PATCH /requests/{id}/status` com `cancellation_reason` composto somente por espaços. | A API responde com HTTP `422` e `detail` informando o tamanho mínimo exigido, pois o valor é normalizado (trim) antes da validação. |

#### Pós-condições

- O status permanece inalterado; nenhum novo registro de histórico é criado.

#### Observações

Nenhuma.

### CT077 — Armazenar o motivo do cancelamento no histórico

| Campo | Informação |
|---|---|
| Funcionalidade | Cancelamento |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF006, RF007, RN021, RN022 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se o motivo de um cancelamento válido é armazenado no campo details do registro de histórico correspondente.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | CANCELED | Transição que exige motivo |
| cancellation_reason | "Cidadão solicitou o cancelamento por telefone." | Motivo válido, acima do mínimo |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Cancelar a solicitação com o motivo informado. | A API responde com HTTP `200`. |
| 2 | Consultar `GET /requests/{id}/history`. | O último registro possui `action: STATUS_CHANGED`, `new_status: CANCELED` e `details` igual ao motivo informado. |

#### Pós-condições

- O motivo permanece disponível de forma permanente no histórico da solicitação.

#### Observações

Nenhuma.

## 9.9. Histórico

### CT078 — Gerar histórico inicial com um único registro de criação

| Campo | Informação |
|---|---|
| Funcionalidade | Histórico |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF007, RN022 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se, imediatamente após a criação, o histórico contém exatamente um registro do tipo REQUEST_CREATED.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Criar uma solicitação com dados válidos. | A API responde com HTTP `201`. |
| 2 | Consultar `GET /requests/{id}/history`. | A resposta contém uma lista com exatamente um item, com `action: REQUEST_CREATED`, `previous_status: null` e `new_status: OPEN`. |

#### Pós-condições

- Nenhum estado adicional é alterado.

#### Observações

Nenhuma.

### CT079 — Registrar histórico em ordem cronológica após uma transição

| Campo | Informação |
|---|---|
| Funcionalidade | Histórico |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF007, RN022, RN023 |
| Evidência no repositório | `app/services/request_service.py`, `app/models.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se, após uma transição de status válida, o histórico passa a conter dois registros em ordem cronológica.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Transicionar a solicitação de OPEN para IN_ANALYSIS. | A API responde com HTTP `200`. |
| 2 | Consultar `GET /requests/{id}/history`. | A resposta contém dois itens: o primeiro com `action: REQUEST_CREATED`, o segundo com `action: STATUS_CHANGED`, ordenados por `created_at` crescente. |

#### Pós-condições

- Nenhum estado adicional é alterado.

#### Observações

Nenhuma.

### CT080 — Rejeitar consulta de histórico de solicitação inexistente

| Campo | Informação |
|---|---|
| Funcionalidade | Histórico |
| Prioridade | Média |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste negativo |
| Requisitos cobertos | RF007, API004 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se a consulta de histórico de um identificador inexistente retorna erro apropriado.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| request_id | 999999 | Identificador não persistido |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `GET /requests/999999/history`. | A API responde com HTTP `404` e `detail` informando que a solicitação não foi encontrada. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Nenhuma.

### CT081 — Confirmar ausência de novo registro de histórico após transição rejeitada

| Campo | Informação |
|---|---|
| Funcionalidade | Histórico |
| Prioridade | Alta |
| Tipo | Negativo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF007, RN022 |
| Evidência no repositório | `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma tentativa de transição de status inválida não gera nenhum novo registro de histórico.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN e histórico contendo apenas o registro de criação.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| new_status | RESOLVED | Transição não permitida a partir de OPEN |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Consultar `GET /requests/{id}/history` e registrar a quantidade de itens. | O histórico contém um único registro (REQUEST_CREATED). |
| 2 | Enviar `PATCH /requests/{id}/status` com `new_status = "RESOLVED"`. | A API responde com HTTP `422`. |
| 3 | Consultar novamente `GET /requests/{id}/history`. | A quantidade de itens permanece a mesma do passo 1. |

#### Pós-condições

- Nenhum estado adicional é alterado.

#### Observações

Nenhuma.

## 9.10. Persistência

### CT082 — Confirmar persistência da solicitação criada em nova consulta

| Campo | Informação |
|---|---|
| Funcionalidade | Persistência |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF002, RF003 |
| Evidência no repositório | `app/models.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma solicitação criada é recuperável de forma consistente em uma consulta subsequente.

#### Pré-condições

- A aplicação está em execução e acessível.
- Não existe, para os dados utilizados, nenhuma solicitação ativa (OPEN ou IN_ANALYSIS) com a mesma combinação de documento e serviço.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Criar uma solicitação com dados válidos e registrar o `id` retornado. | A API responde com HTTP `201`. |
| 2 | Consultar `GET /requests/{id}` em uma requisição separada. | Os dados retornados são idênticos aos retornados na criação. |

#### Pós-condições

- A solicitação permanece persistida.

#### Observações

Nenhuma.

### CT083 — Confirmar persistência da alteração de status em consultas subsequentes

| Campo | Informação |
|---|---|
| Funcionalidade | Persistência |
| Prioridade | Alta |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF006, RF003 |
| Evidência no repositório | `app/models.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma alteração de status válida é refletida de forma consistente em consultas posteriores.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Transicionar a solicitação de OPEN para IN_ANALYSIS. | A API responde com HTTP `200`. |
| 2 | Consultar `GET /requests/{id}` em uma requisição separada. | O campo `status` retornado é `IN_ANALYSIS`. |

#### Pós-condições

- A solicitação permanece persistida com o novo status.

#### Observações

Nenhuma.

### CT084 — Confirmar atualização do campo updated_at após transição de status

| Campo | Informação |
|---|---|
| Funcionalidade | Persistência |
| Prioridade | Média |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste baseado em caso de uso |
| Requisitos cobertos | RF006 |
| Evidência no repositório | `app/models.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se o campo updated_at é atualizado após uma transição de status válida, permanecendo diferente do valor original.

#### Pré-condições

- A aplicação está em execução e acessível.
- Existe uma solicitação com status OPEN e o valor de updated_at registrado no momento da criação.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Registrar o valor de `updated_at` retornado na criação. | Valor inicial de `updated_at` registrado. |
| 2 | Transicionar a solicitação de OPEN para IN_ANALYSIS. | A API responde com HTTP `200`. |
| 3 | Comparar o `updated_at` retornado após a transição com o valor inicial. | O novo valor de `updated_at` é posterior ao valor inicial. |

#### Pós-condições

- A solicitação permanece persistida com o novo valor de updated_at.

#### Observações

Nenhuma.

## 9.11. Contrato e tratamento de erros

### CT085 — Confirmar formato de detail em erros de regra de negócio

| Campo | Informação |
|---|---|
| Funcionalidade | Contrato e tratamento de erros |
| Prioridade | Média |
| Tipo | Contrato |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste de contrato de API |
| Requisitos cobertos | API002, API003, API004, API005 |
| Evidência no repositório | `app/routers/requests.py`, `app/exceptions.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se todos os erros originados de regras de negócio (404, 409 e 422 de domínio) expõem o campo detail como uma string descritiva.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Provocar um erro de duplicidade (409), um erro de validação de regra de negócio (422) e um erro de identificador inexistente (404), em requisições separadas. | Em todas as respostas, o corpo possui a estrutura `{"detail": "<mensagem em texto>"}`. |

#### Pós-condições

- Nenhum estado adicional é alterado além dos efeitos já descritos nos casos correspondentes.

#### Observações

Nenhuma.

### CT086 — Diferenciar o formato de erro de validação automática do Pydantic

| Campo | Informação |
|---|---|
| Funcionalidade | Contrato e tratamento de erros |
| Prioridade | Média |
| Tipo | Contrato |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Teste de contrato de API |
| Requisitos cobertos | API007 |
| Evidência no repositório | `app/schemas.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se erros de validação automática de schema (campo omitido, tipo inválido, enum inválido) possuem estrutura de detail diferente da usada pelas regras de negócio.

#### Pré-condições

- A aplicação está em execução e acessível.

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar uma requisição com um campo obrigatório omitido. | A resposta HTTP `422` possui `detail` como uma lista de objetos, cada um com `type`, `loc`, `msg` e `input`, em vez de uma string única. |

#### Pós-condições

- Nenhum estado é alterado.

#### Observações

Confirma, por evidência de contrato, a distinção entre VAL001/VAL002/VAL003 (camada de schema) e RN002/RN004/RN005/RN006/RN007/RN008/RN018/RN019/RN020/RN021 (camada de serviço), reforçando a rastreabilidade do CT008, CT027, CT049, CT058 e CT072.

## 10. Matriz de rastreabilidade

| Requisito ou regra | Descrição | Casos de teste | Prioridade predominante | Situação da cobertura |
|---|---|---|---|---|
| RF001 | Verificar disponibilidade da API (GET /health). | CT001 | Média | Coberto |
| RF002 | Criar solicitação de atendimento (POST /requests). | CT002, CT003, CT004, CT005, CT006, CT007, CT008, CT009, CT010, CT011, CT012, CT013, CT014, CT015, CT016, CT017, CT018, CT019, CT020, CT021, CT022, CT023, CT024, CT025, CT026, CT027, CT028, CT029, CT030, CT031, CT032, CT033, CT034, CT035, CT036, CT037, CT038, CT039, CT040, CT041, CT042, CT043, CT044, CT045, CT046, CT082 | Alta | Coberto |
| RF003 | Consultar solicitação por identificador (GET /requests/{id}). | CT047, CT048, CT049, CT082, CT083 | Média | Coberto |
| RF004 | Listar solicitações (GET /requests). | CT050, CT051, CT059, CT060, CT061 | Média | Coberto |
| RF005 | Filtrar solicitações listadas por status, prioridade, documento, serviço e prazo. | CT052, CT053, CT054, CT055, CT056, CT057, CT058 | Média | Coberto |
| RF006 | Alterar status da solicitação (PATCH /requests/{id}/status). | CT062, CT063, CT064, CT065, CT066, CT067, CT068, CT069, CT070, CT071, CT072, CT073, CT074, CT075, CT076, CT077, CT083, CT084 | Crítica | Coberto |
| RF007 | Consultar histórico da solicitação (GET /requests/{id}/history). | CT077, CT078, CT079, CT080, CT081 | Alta | Coberto |
| RN001 | O documento do cidadão deve ser normalizado (remoção de caracteres não numéricos) antes da validação. | CT003, CT046, CT054 | Alta | Coberto |
| RN002 | O documento normalizado deve possuir exatamente 11 caracteres. | CT004, CT005, CT006, CT007 | Alta | Coberto |
| RN003 | O nome do serviço deve ser normalizado (remoção de espaços nas extremidades). | CT014 | Média | Coberto |
| RN004 | O nome do serviço deve possuir entre 3 e 100 caracteres. | CT009, CT010, CT011, CT012, CT013 | Média | Coberto |
| RN005 | A descrição deve possuir entre 10 e 500 caracteres. | CT015, CT016, CT017, CT018 | Média | Coberto |
| RN006 | O impacto deve estar entre 1 e 5. | CT019, CT020, CT021, CT022 | Alta | Coberto |
| RN007 | A urgência deve estar entre 1 e 5. | CT023, CT024 | Alta | Coberto |
| RN008 | O prazo (due_date) não pode estar no passado. | CT025, CT026 | Alta | Coberto |
| RN009 | O status inicial de toda solicitação criada é sempre OPEN. | CT002, CT028, CT030 | Alta | Coberto |
| RN010 | A prioridade é calculada automaticamente pelo sistema e nunca informada pelo cliente. | CT002, CT029, CT031, CT032, CT033, CT034, CT035, CT036, CT037, CT038 | Crítica | Coberto |
| RN011 | Soma impacto+urgência de 2 a 3 resulta em prioridade LOW. | CT031, CT032, CT033, CT034, CT035, CT036, CT037, CT038 | Crítica | Coberto |
| RN012 | Soma impacto+urgência de 4 a 6 resulta em prioridade MEDIUM. | CT031, CT032, CT033, CT034, CT035, CT036, CT037, CT038 | Crítica | Coberto |
| RN013 | Soma impacto+urgência de 7 a 8 resulta em prioridade HIGH. | CT031, CT032, CT033, CT034, CT035, CT036, CT037, CT038 | Crítica | Coberto |
| RN014 | Soma impacto+urgência de 9 a 10 resulta em prioridade CRITICAL. | CT002, CT031, CT032, CT033, CT034, CT035, CT036, CT037, CT038 | Crítica | Coberto |
| RN015 | Não pode existir mais de uma solicitação ativa (OPEN ou IN_ANALYSIS) do mesmo cidadão para o mesmo serviço. | CT039, CT040, CT044, CT045, CT046 | Crítica | Coberto |
| RN016 | A comparação de duplicidade ignora maiúsculas/minúsculas e espaços nas extremidades do nome do serviço. | CT043 | Alta | Coberto |
| RN017 | Solicitações RESOLVED ou CANCELED não bloqueiam nova abertura para o mesmo cidadão e serviço. | CT041, CT042 | Alta | Coberto |
| RN018 | Transições de status permitidas: OPEN→IN_ANALYSIS, OPEN→CANCELED, IN_ANALYSIS→RESOLVED, IN_ANALYSIS→CANCELED. | CT062, CT063, CT064, CT065, CT066, CT067 | Crítica | Coberto |
| RN019 | RESOLVED e CANCELED são estados finais, sem transições de saída. | CT068, CT069 | Crítica | Coberto |
| RN020 | Não é permitida transição para o mesmo status atual. | CT070 | Alta | Coberto |
| RN021 | Cancelamento exige cancellation_reason com no mínimo 10 caracteres após remoção de espaços nas extremidades. | CT063, CT066, CT073, CT074, CT075, CT076, CT077 | Alta | Coberto |
| RN022 | Toda criação e toda transição válida geram um registro de histórico. | CT002, CT062, CT063, CT065, CT066, CT077, CT078, CT079, CT081 | Crítica | Coberto |
| RN023 | O histórico é retornado em ordem cronológica. | CT079 | Alta | Coberto |
| RN024 | A listagem é ordenada por prioridade (CRITICAL > HIGH > MEDIUM > LOW), depois por prazo mais próximo, depois por data de criação. | CT059, CT060, CT061 | Alta | Coberto |
| VAL001 | Campos obrigatórios omitidos são rejeitados pelo Pydantic/FastAPI antes da camada de serviço. | CT008 | Média | Coberto |
| VAL002 | Valores com formato/tipo inválido (ex.: data, enum) são rejeitados pelo Pydantic/FastAPI. | CT027, CT072 | Média | Coberto |
| VAL003 | Identificadores de path com tipo inválido (não numérico) são rejeitados pelo FastAPI. | CT049, CT058 | Baixa | Coberto |
| API001 | Criação bem-sucedida retorna HTTP 201 com o recurso criado. | CT002 | Crítica | Coberto |
| API002 | Duplicidade ativa retorna HTTP 409 com campo detail. | CT039, CT040, CT043, CT046, CT085 | Crítica | Coberto |
| API003 | Violação de regra de negócio de validação retorna HTTP 422 com campo detail (string). | CT004, CT006, CT007, CT009, CT010, CT013, CT015, CT018, CT019, CT022, CT023, CT024, CT025, CT073, CT074, CT076, CT085 | Alta | Coberto |
| API004 | Identificador inexistente retorna HTTP 404 com campo detail (string). | CT048, CT071, CT080, CT085 | Média | Coberto |
| API005 | Transição de status inválida retorna HTTP 422 com campo detail (string). | CT064, CT067, CT068, CT069, CT070, CT085 | Crítica | Coberto |
| API006 | Health check retorna HTTP 200 com corpo {"status": "ok"}. | CT001 | Média | Coberto |
| API007 | Erros de validação automática do Pydantic retornam HTTP 422 com detail em formato de lista estruturada, diferente do formato usado pelas regras de negócio. | CT008, CT027, CT049, CT058, CT072, CT086 | Média | Coberto |

## 11. Resumo da cobertura planejada

- Quantidade total de casos especificados: **86**
- Quantidade por funcionalidade:
  - Disponibilidade: 1
  - Criação: 29
  - Prioridade: 8
  - Duplicidade: 8
  - Consulta: 3
  - Listagem e filtros: 12
  - Atualização de status: 11
  - Cancelamento: 5
  - Histórico: 4
  - Persistência: 3
  - Contrato e tratamento de erros: 2
- Quantidade por prioridade:
  - Crítica: 19
  - Alta: 32
  - Média: 31
  - Baixa: 4
- Quantidade por tipo:
  - Limite: 30
  - Positivo: 26
  - Negativo: 22
  - Transição: 4
  - Fluxo alternativo: 2
  - Contrato: 2
- Quantidade por técnica de teste:
  - Análise de valor-limite: 30
  - Teste baseado em caso de uso: 11
  - Teste negativo: 10
  - Combinação de condições: 10
  - Transição de estados: 9
  - Particionamento de equivalência: 5
  - Teste de contrato de API: 4
  - Error guessing fundamentado: 4
  - Teste de fluxo alternativo: 2
  - Tabela de decisão: 1
- Requisitos e regras identificados: **41**
- Requisitos e regras cobertos por ao menos um caso: **41**
- Itens bloqueados por ausência de definição: **0**
- Áreas de maior risco (ver seção 12 para detalhes): cálculo de prioridade, duplicidade de solicitação ativa e transições de status.

## 12. Lacunas, ambiguidades e riscos identificados

1. **Possível inconsistência de fuso horário nos timestamps.** As colunas `created_at`/`updated_at` são declaradas com `DateTime(timezone=True)` em `app/models.py`, e o valor é gerado por `datetime.now(timezone.utc)` em `_utc_now()`. Ao executar `POST /requests` localmente, a resposta observada trouxe o campo sem indicador explícito de fuso horário (por exemplo, `2026-08-13T12:44:54.977121`, sem sufixo `Z` ou offset), o que é um comportamento conhecido do SQLite ao armazenar `datetime` com informação de fuso horário. Este é um comportamento que requer esclarecimento: consumidores da API não têm garantia contratual de que o valor retornado é UTC, apesar de essa ser a intenção do código. Recomenda-se um caso de teste dedicado caso o fuso horário se torne um requisito explícito.
2. **Risco de duplicidade sob concorrência.** A verificação de duplicidade (`_has_active_duplicate`) é feita por leitura seguida de escrita (check-then-insert) na camada de aplicação, sem uma restrição de unicidade correspondente no banco de dados. Em cenários de requisições concorrentes para o mesmo cidadão e serviço, existe risco teórico de duas solicitações ativas serem criadas simultaneamente, escapando à regra RN015. Este risco não foi confirmado como defeito, pois exigiria um teste de concorrência, fora do escopo funcional manual desta especificação.
3. **Diferença entre a comparação usada na duplicidade e no filtro de listagem.** A duplicidade (RN016) compara nomes de serviço normalizados em Python (`strip().lower()`), com suporte correto a caracteres acentuados. Já o filtro de listagem por `service_name` (RF005) utiliza `ilike` do SQLAlchemy, cujo comportamento de comparação sem diferenciar maiúsculas/minúsculas no SQLite é garantido apenas para caracteres ASCII. Isso representa um risco identificado — não confirmado como defeito — de que buscas parciais por nomes de serviço com acentuação possam não retornar todos os resultados esperados, dependendo da configuração de collation do SQLite utilizado.
4. **Requisito não definido: edição de dados após a criação.** Não há endpoint para alterar `service_name`, `description`, `impact`, `urgency` ou `due_date` após a criação; apenas o status pode ser alterado (`PATCH /requests/{id}/status`). Não foi encontrada evidência de que essa seja uma lacuna, e sim uma característica do escopo atual do sistema; fica registrada como observação, sem caso de teste dedicado a uma funcionalidade inexistente.
5. **Ausência de paginação na listagem.** `GET /requests` retorna todos os registros correspondentes aos filtros em uma única resposta, sem parâmetros de paginação. Como análises de desempenho e carga estão fora do escopo desta etapa, este ponto é apenas registrado como observação para uma eventual revisão futura de requisitos.
6. **Motivo de cancelamento fora do fluxo de cancelamento.** O schema `StatusUpdateRequest` aceita `cancellation_reason` em qualquer transição, mas o valor só é validado e persistido quando `new_status = CANCELED`; para as demais transições, um valor porventura enviado nesse campo é silenciosamente ignorado. Comportamento coberto indiretamente pelos casos de transição (CT062, CT065, CT067), sem caso dedicado, por não representar risco de negócio identificado.

# Projeto Atlas — Gestão de Atendimentos

## 1. Descrição do projeto

O **Projeto Atlas** é uma API REST didática para gestão de **solicitações de atendimentos prioritários**.

Cada solicitação representa um pedido feito por um cidadão para um determinado serviço público. A solicitação possui impacto, urgência, prazo, status, prioridade calculada automaticamente pelo sistema e um histórico completo de alterações.

O objetivo do sistema é permitir que uma equipe registre, acompanhe e trate solicitações de forma consistente, aplicando regras de negócio claras sobre duplicidade, cálculo de prioridade e transições de status.

Este repositório foi criado para apoiar uma aula de pós-graduação sobre **geração inteligente de casos de teste funcionais com IA**, servindo como base de código para análise de regras de negócio.

## 2. Requisitos

* Python 3.12
* Visual Studio Code (recomendado)

## 3. Estrutura de pastas

```text
projeto-atlas-gestao-atendimentos/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Ponto de entrada da aplicação FastAPI
│   ├── database.py             # Configuração do banco SQLite e sessão
│   ├── models.py                # Modelos ORM (SQLAlchemy)
│   ├── schemas.py                # Schemas Pydantic (entrada/saída)
│   ├── enums.py                  # Enums de status e prioridade
│   ├── exceptions.py             # Exceções de domínio
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── health.py             # Endpoint de health check
│   │   └── requests.py           # Endpoints de solicitações
│   └── services/
│       ├── __init__.py
│       └── request_service.py    # Regras de negócio centralizadas
├── data/
│   └── atlas.db                  # Banco SQLite (criado automaticamente)
├── Docs/                          # Documentação complementar
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## 4. Criando e ativando o ambiente virtual

No terminal, dentro da pasta do projeto:

```bash
python3.12 -m venv .venv
```

Ativar no macOS/Linux:

```bash
source .venv/bin/activate
```

Ativar no Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

## 5. Instalando as dependências

```bash
pip install -r requirements.txt
```

## 6. Iniciando a API

```bash
uvicorn app.main:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`. O banco de dados SQLite é criado automaticamente em `data/atlas.db` na primeira execução.

## 7. Documentação Swagger

Com a aplicação em execução, acesse:

```text
http://127.0.0.1:8000/docs
```

## 8. Resumo das regras de negócio

* **Abertura de solicitação**: o documento do cidadão é normalizado (apenas dígitos) e deve conter exatamente 11 caracteres; o nome do serviço e a descrição são normalizados (sem espaços nas extremidades) e devem respeitar limites de tamanho; impacto e urgência devem estar entre 1 e 5; o prazo não pode estar no passado; status inicial é sempre `OPEN`.
* **Cálculo de prioridade**: `impact + urgency` define a prioridade — 2 a 3 = `LOW`, 4 a 6 = `MEDIUM`, 7 a 8 = `HIGH`, 9 a 10 = `CRITICAL`. A prioridade nunca é informada pelo cliente.
* **Duplicidade de solicitação ativa**: um mesmo cidadão não pode ter duas solicitações ativas (`OPEN` ou `IN_ANALYSIS`) para o mesmo serviço. Solicitações `RESOLVED` ou `CANCELED` não bloqueiam uma nova abertura.
* **Transições de status**: `OPEN` → `IN_ANALYSIS` ou `CANCELED`; `IN_ANALYSIS` → `RESOLVED` ou `CANCELED`; `RESOLVED` e `CANCELED` são finais. Cancelamentos exigem `cancellation_reason` com pelo menos 10 caracteres. Toda transição válida gera um registro de histórico.
* **Consulta**: a listagem aceita filtros por status, prioridade, documento do cidadão, nome do serviço e intervalo de prazo, ordenando por prioridade (`CRITICAL` → `HIGH` → `MEDIUM` → `LOW`), prazo mais próximo e data de criação.
* **Histórico**: cada solicitação mantém um histórico cronológico e imutável via endpoints públicos, registrando a criação e cada mudança válida de status.

## 9. Endpoints

| Método  | Rota                              | Finalidade                             |
| ------- | ---------------------------------- | --------------------------------------- |
| `GET`   | `/health`                          | Verificar se a API está disponível.     |
| `POST`  | `/requests`                        | Criar uma solicitação.                  |
| `GET`   | `/requests`                        | Listar solicitações e aplicar filtros.  |
| `GET`   | `/requests/{request_id}`           | Consultar uma solicitação específica.   |
| `PATCH` | `/requests/{request_id}/status`    | Alterar o status da solicitação.        |
| `GET`   | `/requests/{request_id}/history`   | Consultar o histórico da solicitação.   |

## 10. Exemplos de corpos JSON

### Criar solicitação

`POST /requests`

```json
{
  "citizen_document": "12345678901",
  "service_name": "Poda de árvore",
  "description": "Árvore com galhos comprometendo a rede elétrica da rua.",
  "impact": 4,
  "urgency": 5,
  "due_date": "2026-09-01"
}
```

### Alterar status para IN_ANALYSIS

`PATCH /requests/1/status`

```json
{
  "new_status": "IN_ANALYSIS"
}
```

### Cancelar solicitação

`PATCH /requests/1/status`

```json
{
  "new_status": "CANCELED",
  "cancellation_reason": "Cidadão solicitou o cancelamento por telefone."
}
```

## Aviso

> Este repositório foi criado para apoiar a análise de regras de negócio e a geração de casos de teste funcionais. Os testes automatizados não fazem parte desta etapa.

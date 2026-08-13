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
│   ├── CASOS_DE_TESTE_FUNCIONAIS.md  # Casos de teste funcionais gerados a partir do prompt.md
│   ├── PAINEL_ANALISE_TESTES.html    # Painel de cobertura PLANEJADA (não executa testes; abrir no navegador)
│   ├── PAINEL_COBERTURA_TESTES.html  # Painel de resultado REAL da suíte pytest (testes e cobertura de código)
│   ├── ANALISE_DADOS_QUALIDADE.md    # Cruzamento entre planejamento e execução real (achados de qualidade)
│   └── PAINEL_ANALISE_DADOS_QUALIDADE.html  # Painel visual da análise acima
├── tests/                          # Suíte automatizada (pytest), baseada nos casos em Docs/
│   ├── conftest.py                 # Fixture do cliente de teste com banco SQLite em memória
│   ├── helpers.py                  # Funções auxiliares de payload e datas para os testes
│   ├── test_disponibilidade.py
│   ├── test_criacao.py
│   ├── test_prioridade.py
│   ├── test_duplicidade.py
│   ├── test_consulta.py
│   ├── test_listagem_filtros.py
│   ├── test_atualizacao_status.py
│   ├── test_cancelamento.py
│   ├── test_historico.py
│   ├── test_persistencia.py
│   └── test_contrato_erros.py
├── .env.example
├── .gitignore
├── prompt.md                      # Prompt de QA usado para gerar os casos de teste manuais em Docs/
├── prompt-cobertura-testes.md      # Prompt usado para gerar os testes automatizados e o painel de cobertura
├── pytest.ini                      # Configuração do pytest e do pytest-cov
├── README.md
├── requirements.txt
└── requirements-dev.txt            # Dependências extras para rodar os testes (pytest, pytest-cov, httpx)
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

## 11. Geração de casos de teste com IA (prompt.md)

O arquivo [`prompt.md`](./prompt.md) contém um prompt de engenharia de qualidade que instrui um agente de IA (usado neste projeto: Claude, via Claude Code) a analisar integralmente o código-fonte deste repositório e produzir, sem alterar nenhum arquivo de produção, dois artefatos de análise:

* `Docs/CASOS_DE_TESTE_FUNCIONAIS.md` — especificação completa de casos de teste funcionais, manuais e rastreáveis, com identificação, escopo, estratégia de teste, catálogo de dados de teste, casos de teste (agrupados por funcionalidade e numerados sequencialmente), matriz de rastreabilidade, resumo da cobertura planejada e lacunas/riscos identificados.
* `Docs/PAINEL_ANALISE_TESTES.html` — painel visual, responsivo e autocontido (HTML/CSS/JS puros, sem dependências externas), com indicadores quantitativos, distribuição por prioridade/tipo/funcionalidade/técnica/risco, matriz de risco e uma tabela de rastreabilidade navegável e filtrável. O painel deixa explícito que representa **cobertura planejada da especificação**, não execução de testes.

### Como executar o prompt

1. Abra este repositório em um agente de IA com acesso de leitura/escrita ao código (por exemplo, o Claude Code).
2. Peça ao agente para executar o conteúdo de `prompt.md` (ex.: "execute o prompt.md").
3. O agente deve ler o código-fonte listado no prompt, projetar os casos de teste e gerar os dois arquivos dentro de `Docs/`.
4. Abra `Docs/PAINEL_ANALISE_TESTES.html` diretamente no navegador (não é necessário servidor) para visualizar o painel.

O `prompt.md` restringe explicitamente o agente a criar apenas esses dois arquivos, sem modificar `app/`, `requirements.txt` ou este README — por isso a atualização deste README e a publicação no GitHub são feitas como passos manuais separados, após a geração dos artefatos.

## 12. Status do projeto — o que já foi realizado

* **API implementada por completo**: todos os endpoints da seção 9, todas as regras de negócio da seção 8 (normalização, cálculo de prioridade, duplicidade, transições de status, histórico e ordenação) e persistência em SQLite.
* **Ambiente validado**: ambiente virtual criado e dependências instaladas com sucesso (com Python 3.13 — em macOS com Python 3.14 como versão padrão, `pydantic-core` não possui wheel pré-compilada e falha ao compilar via PyO3; recomenda-se usar Python 3.12 ou 3.13).
* **Validação funcional manual**: todos os endpoints foram exercitados manualmente (criação com cálculo de prioridade, normalização de documento, bloqueio de duplicidade, validações com HTTP 422, transições de status válidas e inválidas, e consulta de histórico), confirmando o comportamento descrito na seção 8.
* **Publicação no GitHub**: repositório publicado em [rodrygofesantos/projeto-atlas-gestao-atendimentos](https://github.com/rodrygofesantos/projeto-atlas-gestao-atendimentos).
* **Casos de teste e painel de análise gerados por IA**: especificação funcional completa (86 casos de teste rastreáveis a 41 requisitos/regras) e painel de análise gerados a partir de `prompt.md`, disponíveis em `Docs/CASOS_DE_TESTE_FUNCIONAIS.md` e `Docs/PAINEL_ANALISE_TESTES.html`.
* **Testes automatizados e cobertura de código**: suíte `pytest` com 87 testes (implementando os 86 casos especificados, mais um teste extra que documenta uma lacuna identificada na análise), atingindo **98,5% de cobertura de linhas** em `app/` — ver seção 13.

## 13. Testes automatizados e cobertura de código

A pasta `tests/` contém uma suíte `pytest` que automatiza os casos especificados em `Docs/CASOS_DE_TESTE_FUNCIONAIS.md`. Cada função de teste referencia o identificador do caso (`CTxxx`) no nome, para rastreabilidade com o documento. O prompt usado para gerar essa suíte e o painel de cobertura está em [`prompt-cobertura-testes.md`](./prompt-cobertura-testes.md) — diferente de [`prompt.md`](./prompt.md), que gera apenas a especificação manual, sem executar nada.

Cada teste roda contra um banco SQLite **em memória**, isolado por teste (via `dependency_overrides` do FastAPI), sem tocar no arquivo `data/atlas.db`.

### Instalando as dependências de teste

```bash
pip install -r requirements-dev.txt
```

### Rodando a suíte com cobertura

```bash
pytest
```

O `pytest.ini` já configura `--cov=app --cov-report=term-missing`, então o comando acima roda os testes e imprime a cobertura por arquivo, com as linhas não exercitadas. Para um relatório navegável no navegador:

```bash
pytest --cov=app --cov-report=html
open htmlcov/index.html
```

### Resultado observado

87 testes, 100% de sucesso, 98,5% de cobertura de linhas em `app/` (a única lacuna são as linhas do gerenciamento de sessão em `app/database.py` usadas apenas em produção, substituídas nos testes pelo banco em memória).

Durante a escrita dos testes, uma imprecisão foi encontrada e corrigida no `Docs/CASOS_DE_TESTE_FUNCIONAIS.md`: o caso de filtro por nome de serviço (CT055) descrevia "busca parcial", mas o código usa `ilike()` sem wildcards `%`, ou seja, o filtro exige o valor completo (correspondência exata, case-insensitive apenas para ASCII). O documento e o painel HTML já foram atualizados para refletir o comportamento real.

### Painel de cobertura e testes automatizados

`Docs/PAINEL_COBERTURA_TESTES.html` é um painel autocontido (sem dependências externas) com o **resultado real** de uma execução da suíte: quantidade de testes, aprovados/reprovados, percentual de cobertura por arquivo (com as linhas exatas não cobertas) e quantidade de testes por área funcional. Diferente de `Docs/PAINEL_ANALISE_TESTES.html` (que é planejamento e não executa nada), este painel reflete números de uma execução de fato — e por isso é um retrato do commit indicado em seu cabeçalho. Para atualizá-lo após mudanças no código ou nos testes:

```bash
pytest --cov=app --cov-report=json:coverage.json --junitxml=junit.xml
```

e regenere o painel a partir desses dois arquivos (`coverage.json` e `junit.xml`).

## 14. Análise de dados de qualidade

`Docs/ANALISE_DADOS_QUALIDADE.md` (e seu painel visual, `Docs/PAINEL_ANALISE_DADOS_QUALIDADE.html`) cruza o planejamento de testes com o resultado real de execução para responder perguntas que nenhum dos dois painéis anteriores responde isoladamente — por exemplo, se o esforço de teste está de fato concentrado nas áreas de maior risco, e se a automação cobre o que foi especificado. Os dados são extraídos programaticamente dos dois painéis já publicados (sem digitação manual), garantindo que a análise nunca diverge dos números originais. Principais achados:

* O grupo de risco **Crítico** tem 100% dos casos voltados a expor defeito (negativo/limite/transição); nenhum é só caminho feliz.
* A automação cobre **100% dos 86 casos planejados**, mais um teste extra que documenta uma lacuna real encontrada durante a implementação.
* 8 requisitos/regras dependem de um único caso de teste — candidatos a atenção especial em revisões futuras.
* Toda a cobertura de código real está no teto (100% em regras de negócio); a lacuna existente é só infraestrutura de sessão de banco, usada apenas em produção.

## Aviso

> Este repositório foi criado originalmente para apoiar a análise de regras de negócio e a geração de casos de teste funcionais, sem testes automatizados. Uma suíte automatizada (pytest) e um relatório de cobertura de código foram adicionados posteriormente — ver seção 13.

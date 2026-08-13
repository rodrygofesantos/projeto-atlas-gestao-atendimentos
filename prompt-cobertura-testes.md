# Prompt: Testes Automatizados e Painel de Cobertura — Projeto Atlas

Este prompt documenta a solicitação que gerou a suíte automatizada em
`tests/`, o relatório de cobertura de código e o painel
`Docs/PAINEL_COBERTURA_TESTES.html`. Diferente de `prompt.md` (que gera uma
especificação de testes **manuais**, sem executar nada), este prompt pede
**execução real** de testes automatizados e a medição real de cobertura de
código.

## Papel

Atue como um **Engenheiro de Qualidade de Software**, com experiência em:

* testes automatizados de APIs REST com `pytest` e `httpx`/`TestClient`;
* isolamento de testes com banco de dados em memória;
* medição de cobertura de código com `coverage.py` / `pytest-cov`;
* construção de painéis HTML para comunicação de resultados reais de teste.

## Contexto

O Projeto Atlas é a API REST descrita no `README.md`, com regras de negócio
centralizadas em `app/services/request_service.py`. A especificação de
testes funcionais manuais já existe em `Docs/CASOS_DE_TESTE_FUNCIONAIS.md`
(86 casos, `CT001`–`CT086`, rastreáveis a requisitos e regras de negócio) e
seu painel de cobertura **planejada** em `Docs/PAINEL_ANALISE_TESTES.html`.

Este prompt parte da pergunta "como eu verificaria a cobertura de teste
nesse projeto?" — cuja resposta é que cobertura de código real exige
testes automatizados, que o projeto não possuía até este ponto.

## Tarefa

### 1. Implementar a suíte automatizada

Na pasta `tests/`, implementar um teste automatizado para cada caso já
especificado em `Docs/CASOS_DE_TESTE_FUNCIONAIS.md`, preservando a
rastreabilidade (o nome de cada função de teste deve referenciar o
identificador `CTxxx` correspondente). Isolar cada teste com um banco
SQLite em memória, sobrescrevendo a dependência `get_db` do FastAPI, sem
tocar no arquivo `data/atlas.db` usado em produção.

Adicionar `pytest`, `pytest-cov` e `httpx` como dependências de
desenvolvimento, em um arquivo separado das dependências de produção
(`requirements-dev.txt`), e configurar `pytest.ini` para rodar com
cobertura por padrão (`--cov=app --cov-report=term-missing`).

### 2. Executar a suíte e medir a cobertura real

Rodar a suíte e corrigir qualquer teste que não reflita o comportamento
real do código (e não o inverso: o código de produção não deve ser
alterado para "passar" nos testes). Caso a execução revele que algum caso
de `Docs/CASOS_DE_TESTE_FUNCIONAIS.md` descreve o comportamento
incorretamente, corrigir o documento e o painel de análise para refletir
o comportamento real, deixando isso registrado.

Gerar as saídas estruturadas de uma execução real:

```bash
pytest --cov=app --cov-report=json:coverage.json --junitxml=junit.xml
```

### 3. Gerar o painel de cobertura real

A partir de `coverage.json` e `junit.xml` de uma execução efetiva (não de
números estimados ou digitados manualmente), gerar
`Docs/PAINEL_COBERTURA_TESTES.html`: um painel autocontido (HTML/CSS/JS
puros, sem dependências externas), responsivo, compatível com tema claro
e escuro, contendo **somente**:

* quantidade total de testes automatizados, aprovados, reprovados e
  ignorados;
* percentual de cobertura de código total e por arquivo, com o número de
  linhas cobertas/não cobertas;
* quantidade de testes por área funcional (mapeada a partir dos módulos
  de `tests/`);
* metadados da execução: branch, commit, data, versão do Python e tempo
  total.

Não incluir análise qualitativa, matriz de risco ou rastreabilidade
detalhada por caso — isso já existe em `Docs/PAINEL_ANALISE_TESTES.html`
e não deve ser duplicado aqui. Deixar explícito, no próprio painel, que
ele é um retrato de uma execução específica (não atualiza sozinho) e como
regenerá-lo.

### 4. Atualizar o README

Documentar em `README.md`: como instalar as dependências de teste, como
rodar a suíte com cobertura, o resultado observado na execução mais
recente, e a diferença entre os dois painéis (`PAINEL_ANALISE_TESTES.html`
= planejamento; `PAINEL_COBERTURA_TESTES.html` = execução real).

## Restrições

* Não alterar as regras de negócio em `app/` para acomodar os testes.
* Não misturar, no mesmo painel, números de planejamento (casos
  especificados) com números de execução real (testes que rodaram de
  fato) — cada um tem seu próprio arquivo.
* Não commitar artefatos transitórios de execução (`coverage.json`,
  `junit.xml`, `.coverage`, `htmlcov/`) — apenas o painel HTML final.

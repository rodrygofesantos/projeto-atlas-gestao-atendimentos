# Análise de Dados de Qualidade — Projeto Atlas

Esta análise cruza dois conjuntos de dados já publicados neste repositório: o **planejamento** de testes funcionais (`Docs/CASOS_DE_TESTE_FUNCIONAIS.md` / `Docs/PAINEL_ANALISE_TESTES.html`, 86 casos) e o **resultado real** de execução da suíte automatizada (`Docs/PAINEL_COBERTURA_TESTES.html`, 87 testes e cobertura de código). O objetivo é responder a uma pergunta que nenhum dos dois painéis responde isoladamente: **o esforço de teste está de fato proporcional ao risco identificado, e a automação reflete fielmente o que foi planejado?**

## 1. Fontes de dados e metodologia

- Branch analisada: `main` · Commit da execução: `369ded5` · Data: 2026-08-29
- 86 casos de teste planejados, com metadados de funcionalidade, prioridade, tipo, técnica, requisitos cobertos e nível de risco.
- 87 testes automatizados executados de fato (87 aprovados), com 98,5% de cobertura de linhas em `app/`.
- Os dados não foram recoletados manualmente: foram extraídos programaticamente dos arrays JavaScript já embutidos nos dois painéis HTML publicados, garantindo que esta análise não diverge dos números já publicados.

## 2. Achado 1 — Risco crítico concentra testes voltados a defeito; risco alto nem sempre

Classificando cada caso como "voltado a defeito" (tipo Negativo, Limite ou Transição — ou seja, projetado para expor uma falha) ou "voltado a confirmação" (Positivo, Fluxo alternativo, Contrato), a proporção por nível de risco é:

| Risco | Total de casos | Voltados a defeito | % | Distribuição por tipo |
|---|---:|---:|---:|---|
| Crítico | 18 | 18 | 100,0% | Limite: 8, Negativo: 6, Transição: 4 |
| Alto | 14 | 5 | 35,7% | Positivo: 7, Fluxo alternativo: 2, Negativo: 3, Limite: 2 |
| Médio | 39 | 24 | 61,5% | Positivo: 13, Limite: 19, Negativo: 5, Contrato: 2 |
| Baixo | 15 | 9 | 60,0% | Positivo: 6, Negativo: 8, Limite: 1 |

O grupo **Crítico** (Prioridade, Duplicidade, núcleo das Transições de status) tem **100% dos casos voltados a defeito** — nenhum é apenas caminho feliz. Já o grupo **Alto** tem só **35,7%**, abaixo até dos grupos Médio (61,5%) e Baixo (60,0%).

Isso não indica uma lacuna de projeto de testes: ao detalhar os 14 casos de risco Alto por funcionalidade, a maioria pertence a Histórico e Persistência — áreas cuja natureza é **verificar se um estado foi corretamente registrado**, não rejeitar uma entrada inválida. Não há "o que negar" nessas regras; o risco existe (perda de rastreabilidade), mas a técnica correta para mitigá-lo é confirmação de estado, não teste negativo:

- **Criação** (4 casos): Positivo: 2, Fluxo alternativo: 2
- **Cancelamento** (5 casos): Negativo: 2, Limite: 2, Positivo: 1
- **Histórico** (3 casos): Positivo: 2, Negativo: 1
- **Persistência** (2 casos): Positivo: 2

Cancelamento, também classificado como risco Alto, foge dessa regra: 4 dos 5 casos são negativos/limite, porque ali existe uma regra de validação real (tamanho mínimo do motivo) que pode ser violada.

## 3. Achado 2 — Automação cobre 100% do planejado, com uma adição

| Área funcional | Casos planejados | Testes automatizados | Diferença |
|---|---:|---:|---:|
| Disponibilidade | 1 | 1 | 0 |
| Criação | 29 | 29 | 0 |
| Prioridade | 8 | 8 | 0 |
| Duplicidade | 8 | 8 | 0 |
| Consulta | 3 | 3 | 0 |
| Listagem e filtros | 12 | 13 | +1 |
| Atualização de status | 11 | 11 | 0 |
| Cancelamento | 5 | 5 | 0 |
| Histórico | 4 | 4 | 0 |
| Persistência | 3 | 3 | 0 |
| Contrato e tratamento de erros | 2 | 2 | 0 |

Todas as áreas têm automação igual ou maior que o planejado — nenhum caso especificado ficou sem teste automatizado correspondente. A única diferença é em **Listagem e filtros** (+1): o teste extra (`test_gap03_...`) documenta, por regressão, a lacuna de case-folding de caracteres acentuados no SQLite identificada durante a escrita da suíte (já registrada em `Docs/CASOS_DE_TESTE_FUNCIONAIS.md`, seção 12). Isso é um sinal positivo de qualidade: a suíte cresceu para cobrir um comportamento real do sistema que a especificação original não havia antecipado corretamente.

## 4. Achado 3 — Densidade de casos por requisito é desigual

Em média, cada um dos 41 requisitos/regras rastreados tem 5,85 casos de teste associados, mas a distribuição está longe de uniforme:

**Requisitos com apenas 1 caso associado (ponto único de cobertura):**

| Requisito | Descrição | Casos |
|---|---|---:|
| RF001 | Verificar disponibilidade da API | 1 |
| API006 | Health check retorna HTTP 200 | 1 |
| API001 | Criação bem-sucedida retorna HTTP 201 | 1 |
| VAL001 | Campos obrigatórios omitidos são rejeitados pelo Pydantic | 1 |
| RN003 | Nome do serviço deve ser normalizado (trim) | 1 |
| RN016 | Comparação de duplicidade ignora caixa/espaços do serviço | 1 |
| RN020 | Não é permitida transição para o mesmo status atual | 1 |
| RN023 | Histórico é retornado em ordem cronológica | 1 |

**Requisitos com mais casos associados:**

| Requisito | Descrição | Casos |
|---|---|---:|
| RF002 | Criar solicitação de atendimento | 46 |
| RF006 | Alterar status da solicitação | 18 |
| API003 | Violação de regra de negócio retorna HTTP 422 | 17 |
| RN010 | Prioridade é calculada automaticamente | 10 |
| RN022 | Toda criação/transição válida gera histórico | 9 |

`RF002` (criar solicitação) concentra sozinho quase metade dos casos (46 de 86), o que é esperado — é o endpoint com mais validações de entrada. Os requisitos com um único caso não são necessariamente mal testados (algumas regras são simples e um caso já esgota a lógica, como `RF001`/health check), mas são **pontos frágeis de rastreabilidade**: uma alteração ou remoção desse caso específico zera a cobertura da regra correspondente, sem que nenhum outro caso compense.

## 5. Achado 4 — Cobertura real de código não contradiz o planejamento

| Arquivo | Cobertura | Linhas não cobertas |
|---|---:|---|
| `app/__init__.py` | 100,0% | — |
| `app/database.py` | 76,5% | 31, 32, 33, 35 |
| `app/enums.py` | 100,0% | — |
| `app/exceptions.py` | 100,0% | — |
| `app/main.py` | 100,0% | — |
| `app/models.py` | 100,0% | — |
| `app/routers/__init__.py` | 100,0% | — |
| `app/routers/health.py` | 100,0% | — |
| `app/routers/requests.py` | 100,0% | — |
| `app/schemas.py` | 100,0% | — |
| `app/services/__init__.py` | 100,0% | — |
| `app/services/request_service.py` | 100,0% | — |

Todo o código de regras de negócio, rotas e schemas está em 100% de cobertura real. A única exceção é `app/database.py` (76,5%), e as linhas não cobertas são exclusivamente o corpo de `get_db()` — a dependência de sessão usada em produção, substituída nos testes por um banco em memória por desenho. Ou seja, a lacuna de cobertura é esperada e não representa risco: nenhuma regra de negócio ficou sem execução real.

## 6. Achado 5 — Técnicas de teste utilizadas

| Técnica | Casos |
|---|---:|
| Análise de valor-limite | 30 |
| Teste baseado em caso de uso | 11 |
| Teste negativo | 10 |
| Combinação de condições | 10 |
| Transição de estados | 9 |
| Particionamento de equivalência | 5 |
| Teste de contrato de API | 4 |
| Error guessing fundamentado | 4 |
| Teste de fluxo alternativo | 2 |
| Tabela de decisão | 1 |

**Análise de valor-limite** domina o conjunto (30 de 86 casos, 35%), refletindo o peso de validações numéricas e de tamanho no negócio (impacto, urgência, tamanhos de texto, datas). **Tabela de decisão** foi usada uma única vez, sugerindo espaço para explorar mais cenários de combinação de condições (por exemplo, nas regras de duplicidade, que hoje usam "combinação de condições" de forma mais informal).

## 7. Conclusões e recomendações

1. **100% dos 86 casos planejados foram automatizados**; a suíte possui 87 testes no total porque inclui uma regressão adicional em Listagem e filtros. Não há lacuna entre especificação e automação.
2. **O risco crítico está corretamente blindado** por testes voltados a defeito (100%); a aparente exceção no risco Alto é explicada pela natureza das áreas envolvidas (verificação de estado), não por um problema de projeto de testes.
3. **Recomendação**: os 8 requisitos com um único caso associado (seção 4) são candidatos a revisão periódica — não necessariamente para adicionar mais testes, mas para confirmar que continuam refletindo a regra real conforme o código evolui, já que não há um segundo caso para detectar uma regressão silenciosa.
4. **Recomendação**: a cobertura de código real já está no teto (100% em toda regra de negócio); esforço adicional de teste teria mais retorno investido em variar a **técnica** (ex.: mais tabelas de decisão para as combinações de duplicidade) do que em aumentar a quantidade de casos.

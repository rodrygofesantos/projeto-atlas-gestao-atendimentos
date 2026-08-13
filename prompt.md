Use este prompt. Ele já está adaptado ao repositório do Projeto Atlas e exige, além da especificação completa, um painel HTML com análise quantitativa e qualitativa coerente com os casos gerados.

# Objetivo: elaborar casos de teste funcionais e um painel de análise da qualidade

## Papel

Atue como um **Analista de Qualidade de Software Sênior**, com experiência em:

* planejamento e análise de testes;
* testes funcionais de APIs REST;
* FastAPI, Pydantic e SQLAlchemy;
* testes baseados em risco;
* técnicas de caixa-preta;
* análise de regras de negócio;
* rastreabilidade entre requisitos, regras e testes;
* documentação técnica de QA;
* análise quantitativa e qualitativa de cobertura funcional;
* construção de painéis HTML para comunicação de resultados de QA.

Adote rigor técnico compatível com uma disciplina de pós-graduação em Engenharia de Qualidade Orientada por Dados.

## Contexto

Analise integralmente o repositório atualmente aberto, correspondente ao sistema:

`Projeto Atlas — Gestão de Atendimentos Prioritários`

Repositório de referência:

`https://github.com/rodrygofesantos/projeto-atlas-gestao-atendimentos`

O Projeto Atlas é uma API REST didática desenvolvida em Python com FastAPI, SQLAlchemy e SQLite. O sistema permite registrar, consultar, priorizar e acompanhar solicitações de atendimento de cidadãos.

Cada solicitação possui, entre outros, os seguintes atributos:

* documento do cidadão;
* nome do serviço;
* descrição;
* impacto;
* urgência;
* prazo;
* prioridade calculada;
* status;
* data de criação;
* data de atualização;
* histórico de alterações.

O código-fonte é a principal fonte de evidência. O README deve apoiar a compreensão, mas não pode ser utilizado como única fonte.

## Resultado esperado

Crie somente os dois artefatos abaixo:

1. `Docs/CASOS_DE_TESTE_FUNCIONAIS.md`
2. `Docs/PAINEL_ANALISE_TESTES.html`

Caso a pasta `Docs` não exista, crie-a.

Não crie nenhum outro documento, script, teste automatizado, dependência, arquivo de configuração ou alteração no código de produção.

## Finalidade de cada artefato

### 1. Especificação de casos de teste

O arquivo `Docs/CASOS_DE_TESTE_FUNCIONAIS.md` deve documentar os casos de teste funcionais completos, manuais e rastreáveis.

### 2. Painel de análise

O arquivo `Docs/PAINEL_ANALISE_TESTES.html` deve ser um painel visual, responsivo e navegável localmente no navegador.

O painel deve apresentar análises quantitativas e qualitativas derivadas exclusivamente dos casos de teste especificados e das evidências encontradas no repositório.

O painel não representa execução de testes. Portanto:

* não informe casos aprovados ou reprovados;
* não informe defeitos confirmados;
* não apresente métricas de cobertura de código;
* não invente percentuais;
* não trate hipóteses como evidências confirmadas;
* deixe claro que os indicadores representam a **cobertura planejada da especificação funcional**.

## Escopo funcional

A análise deve contemplar, quando confirmado pelo código, README ou contratos expostos pela API:

* disponibilidade da API;
* criação de solicitações;
* normalização de dados;
* validações de entrada;
* cálculo automático de prioridade;
* status inicial;
* duplicidade de solicitações ativas;
* consulta por identificador;
* listagem;
* filtros;
* ordenação;
* atualização de status;
* transições de status;
* cancelamento;
* motivo de cancelamento;
* registro de histórico;
* persistência SQLite;
* respostas HTTP;
* contratos JSON;
* mensagens de erro;
* tratamento de identificadores inexistentes;
* fluxos positivos;
* fluxos negativos;
* valores-limite;
* transições de estado;
* recuperação após requisições inválidas.

## Fora do escopo

Não deverão ser avaliados ou documentados nesta etapa:

* desempenho;
* carga;
* estresse;
* escalabilidade;
* segurança ofensiva;
* testes de invasão;
* análise de vulnerabilidades;
* autenticação e autorização, caso não estejam implementadas;
* automação de testes;
* testes unitários;
* cobertura de código;
* análise estática;
* mutação de testes;
* interface gráfica inexistente;
* implantação em produção;
* compatibilidade entre navegadores;
* acessibilidade completa;
* monitoramento de infraestrutura.

## Restrições obrigatórias

Nesta atividade:

* não escreva testes automatizados;
* não crie arquivos Python de teste;
* não adicione dependências;
* não modifique arquivos em `app/`;
* não modifique `requirements.txt`;
* não corrija defeitos;
* não altere o README;
* não altere regras de negócio;
* não modifique o banco de dados versionado;
* não execute uma campanha formal de testes;
* não classifique casos como aprovado ou reprovado;
* não produza relatório de execução;
* não invente requisitos inexistentes;
* não apresente uma suspeita como defeito confirmado.

Uma exploração controlada da API poderá ser realizada apenas se for necessária para esclarecer um contrato ou comportamento. Essa exploração não pode ser registrada como execução formal dos casos de teste.

## Processo de análise obrigatório

### 1. Inspeção do repositório

Antes de escrever qualquer caso de teste, analise efetivamente:

* estrutura de diretórios;
* `README.md`;
* `requirements.txt`;
* `app/main.py`;
* `app/database.py`;
* `app/models.py`;
* `app/schemas.py`;
* `app/enums.py`;
* `app/exceptions.py`;
* `app/routers/health.py`;
* `app/routers/requests.py`;
* `app/services/request_service.py`;
* arquivos adicionais que afetem o comportamento funcional.

Registre no documento os arquivos efetivamente analisados.

### 2. Identificação de requisitos e regras

Extraia requisitos, regras de negócio, validações, estados, contratos, respostas HTTP e comportamentos observáveis.

Utilize identificadores rastreáveis, por exemplo:

* `RF001`: Verificar disponibilidade da API;
* `RF002`: Criar solicitação de atendimento;
* `RF003`: Consultar solicitação por identificador;
* `RF004`: Listar solicitações;
* `RF005`: Filtrar solicitações;
* `RF006`: Alterar status da solicitação;
* `RF007`: Consultar histórico da solicitação;
* `RN001`: Documento deve ser normalizado antes da validação;
* `RN002`: Documento deve possuir exatamente 11 dígitos após normalização;
* `RN003`: Prioridade deve ser calculada a partir de impacto e urgência;
* `RN004`: Não pode existir duplicidade ativa para o mesmo cidadão e serviço;
* `RN005`: Apenas transições de status permitidas podem ser realizadas;
* `RN006`: Cancelamento exige motivo com tamanho mínimo definido;
* `RN007`: Cada criação ou transição válida deve gerar histórico;
* `VAL001`: Nome do serviço deve respeitar os limites definidos;
* `VAL002`: Descrição deve respeitar os limites definidos;
* `API001`: Criação bem-sucedida deve retornar o código HTTP correspondente;
* `API002`: Duplicidade deve retornar o código HTTP correspondente.

Não presuma os identificadores acima como completos. Amplie-os ou ajuste-os conforme as evidências reais do repositório.

### 3. Análise baseada em risco

Priorize os casos de teste considerando:

* impacto sobre o cidadão e sobre o atendimento;
* possibilidade de corrupção ou inconsistência de dados;
* criticidade da regra;
* complexidade do fluxo;
* dependência entre API, serviço e banco;
* possibilidade de perda de rastreabilidade;
* risco de alteração indevida de status;
* risco de duplicidade;
* risco de classificação incorreta de prioridade;
* frequência de uso esperada.

Utilize as prioridades:

* Crítica;
* Alta;
* Média;
* Baixa.

Casos relacionados a criação, cálculo de prioridade, duplicidade ativa, persistência, transições de status, cancelamento e histórico devem receber prioridade compatível com o risco identificado.

### 4. Técnicas de projeto de testes

Utilize conscientemente as técnicas abaixo e informe a técnica aplicada em cada caso:

* particionamento de equivalência;
* análise de valor-limite;
* tabela de decisão;
* transição de estados;
* teste baseado em caso de uso;
* teste de fluxo alternativo;
* teste negativo;
* teste de contrato de API;
* combinação de condições;
* error guessing fundamentado.

Para limites de tamanho, datas e valores numéricos, avalie quando aplicável:

* imediatamente abaixo do mínimo;
* valor mínimo;
* valor nominal válido;
* valor máximo;
* imediatamente acima do máximo.

Evite explosão combinatória. Selecione combinações representativas e justifique-as pela técnica e pelo risco.

## Cobertura funcional mínima

Os casos de teste devem contemplar os comportamentos abaixo, desde que confirmados no repositório.

### Disponibilidade

* `GET /health`;
* corpo de resposta;
* código HTTP;
* indisponibilidade ou limitação de comportamento, quando houver evidência.

### Criação de solicitação

* criação com dados válidos;
* retorno do identificador;
* status inicial;
* prioridade calculada;
* persistência;
* geração do histórico inicial;
* documento sem máscara;
* documento com máscara;
* normalização do documento;
* documento com menos de 11 dígitos;
* documento com 11 dígitos;
* documento com mais de 11 dígitos;
* comportamento diante de caracteres não numéricos;
* nome do serviço vazio;
* espaços nas extremidades do nome do serviço;
* limites mínimo e máximo do nome do serviço;
* descrição com tamanho inválido;
* limites da descrição;
* normalização de espaços da descrição, se confirmada;
* impacto abaixo, dentro e acima do intervalo permitido;
* urgência abaixo, dentro e acima do intervalo permitido;
* prazo no passado;
* prazo na data atual;
* prazo futuro;
* campos obrigatórios omitidos;
* formato inválido de data;
* prioridade não enviada pelo cliente;
* comportamento diante de campos adicionais no JSON, se confirmado pelo contrato real.

### Cálculo de prioridade

Valide todas as faixas implementadas, incluindo os limites entre elas.

A análise deve verificar combinações válidas de impacto e urgência que resultem em:

* `LOW`;
* `MEDIUM`;
* `HIGH`;
* `CRITICAL`.

Inclua cenários de fronteira entre as faixas de prioridade.

### Duplicidade ativa

* duplicidade para mesmo documento e mesmo serviço;
* comparação após normalização do documento;
* comparação do nome do serviço sem diferença de maiúsculas e minúsculas, se confirmada;
* comparação do nome do serviço após remoção de espaços nas extremidades;
* duplicidade quando a solicitação existente estiver em `OPEN`;
* duplicidade quando a solicitação existente estiver em `IN_ANALYSIS`;
* permissão para nova solicitação após `RESOLVED`;
* permissão para nova solicitação após `CANCELED`;
* solicitações do mesmo cidadão para serviços diferentes;
* solicitações do mesmo serviço para cidadãos diferentes;
* ausência de persistência após bloqueio por duplicidade.

### Consulta por identificador

* solicitação existente;
* identificador inexistente;
* identificador inválido;
* estrutura JSON retornada;
* tipos e valores dos campos;
* código HTTP;
* coerência entre resposta e persistência.

### Listagem e filtros

* listagem vazia;
* listagem com uma solicitação;
* listagem com várias solicitações;
* filtro por status;
* filtro por prioridade;
* filtro por documento do cidadão;
* filtro por nome do serviço;
* filtro de prazo inicial;
* filtro de prazo final;
* intervalo de prazos;
* combinação de filtros;
* filtro sem resultados;
* comportamento diante de valor inválido para enumeração;
* ordenação por prioridade;
* ordenação por prazo;
* ordenação por data de criação;
* comportamento de igualdade ou busca parcial no filtro de serviço, conforme efetivamente implementado.

### Atualização de status

* `OPEN` para `IN_ANALYSIS`;
* `OPEN` para `CANCELED`;
* `IN_ANALYSIS` para `RESOLVED`;
* `IN_ANALYSIS` para `CANCELED`;
* tentativa de repetir o status atual;
* tentativa de transição não permitida;
* tentativa de transição a partir de estado final;
* atualização de solicitação inexistente;
* persistência do novo status;
* atualização de `updated_at`, se observável;
* resposta HTTP;
* ausência de alteração no banco após transição inválida.

### Cancelamento

* cancelamento com motivo válido;
* motivo com menos caracteres que o mínimo;
* motivo exatamente no limite mínimo;
* motivo com espaços nas extremidades;
* motivo omitido;
* motivo informado em transição que não seja cancelamento, se o comportamento estiver implementado;
* armazenamento do motivo no histórico;
* ausência de novo registro de histórico quando o cancelamento for inválido.

### Histórico

* histórico gerado na criação;
* histórico gerado em cada transição válida;
* ordem cronológica;
* ação registrada;
* status anterior;
* status novo;
* detalhes do cancelamento;
* consulta de histórico de solicitação inexistente;
* ausência de histórico indevido após uma operação inválida;
* imutabilidade observável por meio dos endpoints públicos.

### Persistência

* criação persistida no SQLite;
* consulta após criação;
* alteração de status persistida;
* histórico persistido;
* comportamento após reinicialização da aplicação, conforme a configuração real do banco;
* consistência entre `service_requests` e `request_history`.

## Estrutura obrigatória do arquivo de casos de teste

O arquivo `Docs/CASOS_DE_TESTE_FUNCIONAIS.md` deve possuir as seções abaixo.

1. Identificação;
2. Objetivo do documento;
3. Fontes de evidência;
4. Escopo;
5. Fora do escopo;
6. Estratégia de projeto de testes;
7. Premissas e dependências;
8. Catálogo de dados de teste;
9. Casos de teste;
10. Matriz de rastreabilidade;
11. Resumo da cobertura planejada;
12. Lacunas, ambiguidades e riscos identificados.

### Identificação

Inclua:

* sistema;
* versão do documento;
* data da análise;
* branch analisada;
* hash do commit analisado;
* responsável pela especificação;
* tipo de teste;
* status do documento.

Não invente o nome de uma pessoa. Caso não esteja disponível, utilize `A definir`.

### Catálogo de dados de teste

Crie uma tabela de dados reutilizáveis, com identificadores como:

* `DT001`;
* `DT002`;
* `DT003`.

Utilize dados fictícios e não utilize dados pessoais reais.

Não chame um documento de “CPF válido” se o código não validar dígitos verificadores. Utilize descrições tecnicamente corretas, como “documento fictício com 11 dígitos”.

### Casos de teste

Organize os casos por funcionalidade:

* Disponibilidade;
* Criação;
* Prioridade;
* Duplicidade;
* Consulta;
* Listagem e filtros;
* Atualização de status;
* Cancelamento;
* Histórico;
* Persistência;
* Contrato e tratamento de erros.

Utilize numeração única e sequencial:

* `CT001`;
* `CT002`;
* `CT003`.

Não reinicie a numeração em cada seção.

## Modelo obrigatório de caso de teste

Utilize este formato para todos os casos:

```markdown
### CT001 — Criar solicitação com dados válidos e prioridade crítica

| Campo | Informação |
|---|---|
| Funcionalidade | Criação de solicitação |
| Prioridade | Crítica |
| Tipo | Positivo |
| Nível | Sistema |
| Canal | API REST |
| Técnica de teste | Particionamento de equivalência |
| Requisitos cobertos | RF002, RN003, RN007, API001 |
| Evidência no repositório | `app/routers/requests.py`, `app/services/request_service.py` |
| Status da especificação | Pronto para execução |

#### Objetivo

Verificar se uma solicitação válida é criada com status inicial, prioridade calculada e histórico inicial corretos.

#### Pré-condições

- A aplicação está em execução.
- A API está acessível.
- O banco não possui uma solicitação ativa para a combinação de documento e serviço utilizada.

#### Dados de teste

| Campo | Valor | Justificativa |
|---|---|---|
| citizen_document | 12345678901 | Documento fictício com 11 dígitos |
| service_name | Poda de árvore | Valor válido |
| description | Galhos comprometem a rede elétrica da via pública. | Comprimento válido |
| impact | 4 | Combinação válida |
| urgency | 5 | Combinação válida |
| due_date | Data futura | Prazo válido |

#### Passos e resultados esperados

| Id | Ação | Resultado esperado |
|---:|---|---|
| 1 | Enviar `POST /requests` com o corpo definido. | A API aceita a requisição e retorna HTTP `201`. |
| 2 | Examinar o corpo da resposta. | A resposta apresenta identificador, documento normalizado, dados enviados, prioridade `CRITICAL`, status `OPEN` e campos de data. |
| 3 | Consultar `GET /requests/{id}` com o identificador retornado. | A solicitação é recuperada com os mesmos dados persistidos. |
| 4 | Consultar `GET /requests/{id}/history`. | O histórico contém o evento de criação com o novo status `OPEN`. |

#### Pós-condições

- A solicitação permanece persistida.
- O registro poderá ser utilizado por casos independentes, quando a massa permitir.

#### Observações

Nenhuma.
```

## Regras para escrita dos casos

Cada caso deve:

* possuir um objetivo principal;
* possuir título específico;
* possuir prioridade;
* indicar o tipo: positivo, negativo, limite, exceção ou transição;
* informar a técnica de teste;
* indicar requisitos cobertos;
* indicar evidências reais do repositório;
* apresentar pré-condições verificáveis;
* utilizar dados explícitos;
* indicar método HTTP, endpoint, cabeçalhos e corpo quando aplicável;
* apresentar um resultado esperado por passo;
* apresentar pós-condições;
* ser manualmente executável;
* evitar dependência oculta de outros casos;
* utilizar linguagem técnica, clara e impessoal.

Não utilize resultados vagos, como:

* “o sistema deve funcionar corretamente”;
* “a API deve tratar o erro”;
* “uma mensagem apropriada deve ser apresentada”;
* “a requisição deve ser aceita”.

Informe, quando confirmado pela evidência:

* código HTTP;
* estrutura esperada do JSON;
* valor esperado de status;
* valor esperado de prioridade;
* efeito esperado no banco;
* existência ou ausência de histórico;
* operação que não deve ocorrer;
* mensagem ou campo `detail`, quando estiver definido pelo código.

## Regras específicas para API REST

Nos casos de API, informe:

* método HTTP;
* endpoint;
* parâmetros de consulta;
* cabeçalhos relevantes;
* corpo da requisição;
* código HTTP esperado;
* corpo esperado;
* efeito esperado na persistência;
* ausência de efeitos em caso de erro.

Utilize sempre:

`Canal | API REST`

Diferencie, quando aplicável:

* validações automáticas de formato ou tipo realizadas pelo FastAPI/Pydantic;
* regras de negócio validadas no serviço;
* erros de recurso inexistente;
* erros de duplicidade;
* erros de transição de status.

## Tratamento de ambiguidades

Quando houver divergência entre README, código, contrato ou comportamento observável:

1. Não escolha uma interpretação silenciosamente.
2. Registre os arquivos e trechos que sustentam cada evidência.
3. Identifique o impacto sobre os casos de teste.
4. Utilize o status `Bloqueado por definição` apenas quando realmente necessário.
5. Inclua uma pergunta objetiva na seção de lacunas.
6. Não altere o sistema.
7. Não chame uma suspeita de defeito confirmado sem evidência de execução suficiente.

Utilize expressões como:

* “possível inconsistência”;
* “comportamento que requer esclarecimento”;
* “risco identificado”;
* “requisito não definido”;
* “diferença entre documentação e implementação”.

## Matriz de rastreabilidade

Crie uma matriz com, no mínimo:

| Requisito ou regra | Descrição | Casos de teste | Prioridade predominante | Situação da cobertura |
| ------------------ | --------- | -------------- | ----------------------- | --------------------- |

Todo requisito ou regra identificado deve possuir pelo menos um caso relacionado ou uma justificativa explícita para sua ausência.

## Resumo da cobertura planejada

Apresente, sem inventar métricas de execução:

* quantidade total de casos;
* quantidade por funcionalidade;
* quantidade por prioridade;
* quantidade por tipo;
* quantidade por técnica de teste;
* quantidade de requisitos e regras identificados;
* quantidade de requisitos e regras cobertos;
* itens bloqueados por ausência de definição;
* lacunas identificadas;
* áreas de maior risco.

Não apresente percentual de cobertura de código.

# Requisitos do painel HTML

Crie o arquivo:

`Docs/PAINEL_ANALISE_TESTES.html`

O painel deve funcionar localmente em navegador moderno, sem servidor adicional e sem bibliotecas externas, CDNs, imagens remotas ou dependências de rede.

Utilize HTML, CSS e JavaScript puros no mesmo arquivo.

## Fonte dos dados

O painel deve ser alimentado por uma estrutura JavaScript interna que represente todos os casos especificados no documento Markdown.

Cada item da estrutura deve possuir, no mínimo:

* identificador do caso;
* funcionalidade;
* prioridade;
* tipo;
* técnica;
* requisitos cobertos;
* status da especificação;
* nível de risco;
* evidência principal.

Os dados do painel devem corresponder exatamente aos casos descritos em `CASOS_DE_TESTE_FUNCIONAIS.md`.

As contagens devem ser calculadas pelo JavaScript a partir dessa estrutura. Não escreva totais manualmente no HTML.

## Estrutura visual do painel

O painel deve possuir:

### Cabeçalho

* título: `Projeto Atlas — Painel de Análise dos Casos de Teste`;
* subtítulo indicando que se trata de planejamento e especificação;
* branch e hash analisados;
* data da análise;
* aviso visível: `Este painel não representa execução de testes nem cobertura de código.`

### Indicadores principais

Apresente cartões com:

* total de casos especificados;
* casos críticos;
* casos de prioridade alta;
* casos negativos;
* casos de limite;
* requisitos ou regras cobertos;
* itens bloqueados por definição, se existirem;
* funcionalidades cobertas.

### Análise quantitativa

Inclua gráficos ou visualizações acessíveis para:

* distribuição por prioridade;
* distribuição por tipo de teste;
* distribuição por funcionalidade;
* distribuição por técnica de teste;
* distribuição por nível de risco;
* relação entre funcionalidades e quantidade de casos;
* requisitos e regras com maior concentração de casos.

Os gráficos devem ter títulos, legendas textuais e valores visíveis. Não dependa apenas de cores para comunicação.

### Matriz de risco

Apresente uma matriz visual relacionando:

* impacto;
* probabilidade;
* criticidade;
* funcionalidade ou regra associada;
* justificativa baseada em evidências.

Destaque adequadamente áreas como:

* criação;
* cálculo de prioridade;
* duplicidade ativa;
* transições de status;
* cancelamento;
* persistência;
* histórico.

### Análise qualitativa

Inclua seções textuais, objetivas e baseadas na análise, contendo:

* regras de negócio mais críticas;
* principais fluxos cobertos;
* justificativa da priorização;
* pontos de atenção na validação;
* riscos relacionados à integridade dos dados;
* riscos relacionados à rastreabilidade;
* possíveis inconsistências entre documentação e código;
* lacunas de requisito;
* recomendações para a futura execução dos testes;
* ordem sugerida de execução por risco.

Não invente defeitos. Utilize linguagem de análise, como “risco”, “possível inconsistência” e “ponto que requer esclarecimento”.

### Rastreabilidade navegável

Inclua uma tabela pesquisável ou filtrável contendo:

* caso;
* funcionalidade;
* prioridade;
* tipo;
* técnica;
* requisitos;
* status;
* risco.

Permita filtrar, no mínimo, por:

* funcionalidade;
* prioridade;
* tipo;
* status da especificação.

### Qualidade visual

O painel deve:

* ter aparência profissional;
* ser responsivo;
* manter alto contraste;
* utilizar tipografia legível;
* apresentar hierarquia visual clara;
* não usar excesso de cores;
* não usar texto pequeno;
* exibir estados vazios adequadamente;
* funcionar sem dependências externas;
* não apresentar erros no console do navegador.

## Revisão final obrigatória

Antes de concluir:

1. Confirme que somente os dois arquivos solicitados foram criados ou modificados.
2. Confirme que nenhum arquivo de produção foi alterado.
3. Confirme que nenhum teste automatizado foi criado.
4. Verifique se a numeração dos casos é única e sequencial.
5. Verifique se todos os casos têm resultado esperado por passo.
6. Verifique se os valores-limite foram contemplados.
7. Verifique se os fluxos negativos foram contemplados.
8. Verifique se criação, listagem, filtros, status, cancelamento, histórico e persistência possuem cobertura.
9. Verifique se a matriz de rastreabilidade está completa.
10. Verifique se os totais do painel são calculados a partir da estrutura de dados interna.
11. Verifique se os números do painel correspondem ao documento Markdown.
12. Verifique se o painel declara claramente que não há execução de testes nem cobertura de código.
13. Remova duplicidades e casos sem propósito distinto.
14. Revise a gramática, a validade das tabelas Markdown e a consistência dos termos técnicos.

## Entrega

Ao finalizar, informe:

* os dois arquivos criados;
* a quantidade total de casos especificados;
* a distribuição por prioridade;
* as funcionalidades cobertas;
* as principais lacunas e riscos identificados;
* a confirmação de que nenhum código de produção foi alterado;
* a confirmação de que nenhum teste automatizado foi criado.

Não apresente apenas uma amostra. Produza a especificação completa e o painel analítico completo.

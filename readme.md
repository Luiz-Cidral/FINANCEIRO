# Projeto Sistema Financeiro - POO II

Este projeto está sendo desenvolvido paralelamente às aulas de Programação Orientada a Objetos II. Com o objetivo de criar um Sistema de Controle Financeiro Pessoal.

## Pré-Requisitos

Para rodar este projeto, você vai precisar ter instalado na sua máquina:

* python 3.14.7 ou superior

* Bibliotecas listadas no `requirements.txt`

## Instalação

Siga os passos abaixo para instalar os pré-requisitos:

Instalação Python no CMD
```
Python
```

Instação de dependências
```
pip install -r requirements.txt
```

## Entidades
**Conta:** Representa a conta bancária, armazenando o saldo e gerenciando as movimentações financeiras.

**Categoria:** Classifica os gastos (ex: Alimentação, Transporte) e define se a natureza da operação é Receita ou Despesa.

**Lancamento:** Representa um registro de crédito ou débito, contendo valor, data e a categoria associada.

**Fechamento:** Agrupa todos os lançamentos pertencentes a um determinado mês e ano.

**Conciliacao:** É responsável por validar a invariante contábil, conferindo se os totais de débitos e créditos de duas contas batem no período.

**Extrato:** Gera um relatório de resumo final do período, listando totais de movimentações e o saldo líquido.


## Decisões de Projeto

### 1. Cópia vs. Referência no Fechamento
**Decisão:** Utilizou-se **cópia rasa (`list(lancamentos)`)** tanto no construtor da classe `Fechamento` quanto no retorno da `@property lancamentos`.

**Justificativa:** Garantir o princípio do **encapsulamento**. Se mantivéssemos a referência original da lista enviada por fora, qualquer mutação (como `.append()` ou `.clear()`) alteraria o fechamento de forma indevida. Com a cópia, o estado do `Fechamento` fica imutável e protegido contra efeitos colaterais externos.

### 2. Modelagem da Conciliação (Classe própria vs. Método)
**Decisão:** A `Conciliacao` foi modelada como uma **classe separada**.

**Justificativa:** A classe `Fechamento` tem a responsabilidade de consolidar receitas e despesas de um único conjunto de lançamentos, enquanto a `Conciliacao` tem a responsabilidade de verificar a invariante contábil de equivalência entre dois grupos de movimentações (débitos vs. créditos). Isolá-la em uma classe própria evita o acoplamento e facilita a escrita de testes dedicados.

### 3. Tratamento de Exceções e Casos Limite
* **Sem Lançamentos no Período:** Ao tentar gerar um `Extrato` de um fechamento vazio, o sistema lança um `ValueError("Nao e possivel gerar extrato sem lancamentos no periodo")`, pois um extrato estatístico sem movimentações invalida as métricas do relatório.
* **Conciliação não Bate:** O método `Conciliacao.validar()` lança uma exceção `ValueError` detalhada com o saldo final de cada lado, impedindo que uma transação inconsistente seja efetivada no sistema.

## Módulo 3 — Capítulo 1: o problema dos rendimentos

### Análise aplicada ao projeto financeiro

O projeto atual ainda não possui classes ou métodos para investimentos e cálculo de rendimentos. As classes existentes (`Conta`, `Lancamento`, `Fechamento`, `Extrato`, `Conciliacao`, `Categoria` e `Orcamento`) cuidam de contas, receitas e despesas, consolidação e limites de gastos. Portanto, hoje não existe uma lógica de rendimento localizada em uma classe do sistema.

Se a funcionalidade fosse adicionada de forma direta dentro de uma única classe, essa classe poderia acabar contendo condições para cada tipo de investimento, por exemplo poupança, CDB pré-fixado e CDB pós-fixado. Um quarto tipo exigiria alterar esse método e acrescentar outra condição. Com o tempo, a classe reuniria regras diferentes, ficaria mais difícil de testar e qualquer mudança poderia afetar os cálculos existentes.

Na etapa do capítulo 8, esta foi somente a análise pedida: ainda não havia funcionalidade de investimentos nem solução com Strategy. A implementação desse padrão foi feita na etapa seguinte, conforme o capítulo 9.

## Capítulo 9 — Strategy para rendimentos

Foi criada a interface `EstrategiaRendimento` e duas implementações: `RendimentoPoupanca` e `RendimentoCDBPreFixado`. A classe `Aplicacao` recebe e guarda a estratégia no construtor; assim, cada aplicação usa seu próprio tipo de rendimento quando `calcular_rendimento(tempo)` é chamado. O capítulo 10 ampliou o contrato inicial para também considerar o tempo.

As taxas são informadas como percentuais por período. A implementação calcula somente o valor do rendimento, sem somá-lo ao valor aplicado. A decisão de guardar a estratégia na `Aplicacao` foi escolhida porque o tipo da aplicação determina como seu rendimento é calculado.

## Capítulo 10 — Reaproveitando a estratégia para juros

Decisão: reaproveitar a interface `EstrategiaRendimento`, pois juros simples e compostos continuam tendo a mesma responsabilidade: calcular o rendimento de um valor aplicado. A interface foi ampliada para receber também o tempo. A taxa permanece na estratégia escolhida e a `Aplicacao` passa o tempo ao solicitar o cálculo.

Para este exercício, `RendimentoPoupanca` representa o cálculo de juros simples e `RendimentoCDBPreFixado` representa o cálculo de juros compostos. Essa associação é uma simplificação didática; as taxas são percentuais por período e não foram incluídos impostos, taxas ou regras de produtos financeiros reais.

O rendimento continua sendo retornado separadamente do capital aplicado. Por exemplo, `Aplicacao(1000.0, RendimentoPoupanca(1.0)).calcular_rendimento(3)` calcula o rendimento simples de três períodos; já uma aplicação com `RendimentoCDBPreFixado(1.0)` aplica a fórmula composta pelo mesmo prazo.

## Capítulo 11 — Estratégias de correção monetária

Foi criada a interface `EstrategiaCorrecaoMonetaria` com duas implementações: `CorrecaoIPCA` e `CorrecaoINPC`. Cada estratégia recebe uma taxa mensal e calcula o valor corrigido para um prazo em meses. A taxa é um valor informado pelo usuário do objeto; estes exemplos não consultam índices publicados nem representam taxas atuais.

Decisão: manter `EstrategiaCorrecaoMonetaria` separada de `EstrategiaRendimento`. Embora ambas usem Strategy para aplicar uma regra percentual a um valor ao longo do tempo, têm objetivos diferentes: rendimento calcula o ganho de uma aplicação, enquanto correção monetária atualiza um valor para refletir a variação de preços. A estratégia de correção retorna o valor corrigido completo; as estratégias de rendimento continuam retornando apenas o ganho, separado do capital.

As taxas são compostas por período neste exercício, seguindo a fórmula `valor * (1 + taxa / 100) ** tempo`. Isso mantém o exemplo simples e não substitui o cálculo de índices oficiais acumulados, que exigiria os dados de cada período.

## Entrega da Segunda Parte — Estratégias financeiras

### Estratégias de desconto e cupom

Para representar descontos financeiros, `EstrategiaDesconto` define o contrato `calcular_desconto(valor)`. `SemDesconto`, `DescontoPercentual` e `DescontoFixo` são regras intercambiáveis. O `Cupom` representa uma condição promocional com código, início e fim de validade; ele guarda uma `EstrategiaDesconto` e só calcula o desconto quando a data de uso está dentro do período. Assim, o cupom reutiliza a regra em vez de duplicar a fórmula.

### Estratégias de tarifa

Uma tarifa cobrada em uma operação financeira representa o custo adicional equivalente ao frete no exemplo de e-commerce. `EstrategiaTarifa` define o cálculo, com `TarifaFixa` e `TarifaGratisAcimaDe` como duas regras. `Liquidacao` calcula o valor final de uma obrigação financeira, aplicando o desconto do cupom primeiro e a tarifa depois. O mínimo da tarifa é comparado ao valor já descontado, como o frete no exemplo do curso.

### Decisões pedidas na entrega

1. **Interfaces:** juros simples e compostos reutilizam `EstrategiaRendimento`, pois ambos calculam o ganho de uma aplicação. `EstrategiaCorrecaoMonetaria` é separada, pois corrige um valor pela variação de preços. Descontos e tarifas também têm contratos próprios porque reduzem e adicionam valores, respectivamente.
2. **Onde as estratégias ficam:** `Aplicacao` guarda a estratégia de rendimento como atributo, pois ela define o cálculo daquela aplicação. `Cupom` guarda sua estratégia de desconto como atributo, pois a regra faz parte do cupom. `Liquidacao` recebe a estratégia de tarifa como parâmetro no cálculo, pois a tarifa pode variar a cada operação e não precisa ficar presa à obrigação.
3. **Como estender:** é possível criar, por exemplo, `TarifaPorInstituicao` implementando `EstrategiaTarifa` e passá-la para `Liquidacao.calcular_valor_final`. `Liquidacao` não precisa ser alterada para aceitar essa nova regra.

As estratégias de desconto e tarifa e suas classes de uso são testadas em `tests/`, com casos de sucesso e de erro. O cupom aceita as datas inicial e final como válidas. O exemplo não conecta a liquidação a `Lancamento` ou `Conta`: ela calcula um valor a pagar, enquanto essas classes continuam representando movimentações já registradas e o saldo.

## Módulo 4 — Capítulo 12: leitores de extrato

Foi criada a interface `Leitor`, com o método `ler(caminho)` que retorna uma lista de `Lancamento`. `LeitorCSV` e `LeitorJSON` são duas implementações para arquivos com os campos `descricao`, `valor`, `data`, `categoria` e `tipo`. A data deve estar no formato ISO (`AAAA-MM-DD`) e o CSV usa ponto como separador decimal. Cada registro cria uma `Categoria` e um `Lancamento` usando as classes existentes.

O Capítulo 12 introduziu os leitores; para a entrega do Módulo 4 foi acrescentada `CriadorLeitor`, que escolhe `LeitorCSV` ou `LeitorJSON` pelo `FormatoArquivo`. Os formatos genéricos esperam os campos `descricao`, `valor`, `data`, `categoria` e `tipo`.

## Módulo 4 — Capítulo 13: exportadores de relatório

Foi criada a classe abstrata `ExportadorRelatorio`. Seu método concreto `exportar(relatorio, caminho)` obtém o resumo, prepara cabeçalho, corpo e rodapé, pede à subclasse que monte o documento e salva o resultado. `ExportadorCSV`, `ExportadorHTML` e `ExportadorPDF` implementam o método de criação do documento.

Decisão: usar **Factory Method**, com uma subclasse por formato. PDF, CSV e HTML precisam montar estruturas bem diferentes, então cada exportador concentra a criação do próprio documento. A classe base mantém o fluxo comum de exportação, e um novo formato pode ser adicionado com outra subclasse sem alterar esse fluxo. O PDF é uma saída simples de uma página e não usa biblioteca externa.

## Módulo 4 — Capítulo 14: importadores por banco

Foram criados `ImportadorBancoX` e `ImportadorBancoY`, ambos implementando `Leitor` e retornando uma lista de `Lancamento`. O CSV do Banco X usa `descricao`, `valor`, `data`, `categoria` e `tipo`; o CSV do Banco Y usa `historico`, `quantia`, `data_movimento`, `categoria` e `tipo`, que são convertidos para os mesmos campos internos. As datas seguem o formato ISO (`AAAA-MM-DD`) e os valores usam ponto como separador decimal.

Decisão: usar **Simple Factory** em `CriadorImportador`, selecionando o importador por `BancoExtrato`. A escolha depende de um dado de configuração (o banco de origem), e os importadores não têm um fluxo próprio de criação. Isso difere dos exportadores: cada formato de saída monta um documento de maneira distinta dentro de um fluxo comum, por isso eles usam Factory Method. Um novo banco exige uma implementação de `Leitor` e um caso no criador; um novo formato de relatório exige uma subclasse de `ExportadorRelatorio`.

Para os leitores por formato também foi usada **Simple Factory**: a escolha entre CSV e JSON é um dado simples (`FormatoArquivo`), sem um fluxo de criação próprio. `CriadorLeitor` e `CriadorImportador` atendem a decisões diferentes: um escolhe o formato genérico; o outro escolhe a estrutura específica de um banco.

## Módulo 4 — Capítulo 15: injeção de dependências

`ServicoImportacao` recebe `CriadorLeitor`, `CriadorImportador` e `ExportadorRelatorio` pelo construtor. Seu método `importar` usa uma das duas fábricas de entrada: `formato` para arquivos genéricos CSV/JSON ou `banco` para layouts bancários específicos. Depois coordena a leitura, a criação de `Fechamento` e `Extrato`, e a exportação do relatório. O serviço cria `Fechamento` e `Extrato` internamente porque são os resultados do processamento dos lançamentos, não colaboradores substituíveis; fábricas e exportador são recebidos para poderem ser trocados sem alterar o serviço.

`montar_aplicacao()` em `composicao.py` é a raiz de composição: cria as duas fábricas, escolhe o exportador CSV padrão e entrega tudo ao serviço. Para trocar uma implementação, como usar `ExportadorHTML` ou um leitor dublê, basta montar essa dependência no ponto de composição ou no teste.

Com as dependências injetadas, os testes podem substituir as fábricas, o leitor e o exportador por dublês sem editar `ServicoImportacao`. Assim, o teste unitário do fluxo não precisa abrir um arquivo de entrada real nem usar um exportador concreto. No teste de integração, os colaboradores reais confirmam que arquivos CSV/JSON ou layouts bancários podem gerar e exportar o fechamento do período.

## Módulo 5 — Capítulo 16: identidade e repositório de lançamentos

`Lancamento` agora começa sem identidade (`id is None`). `RepositorioLancamentoMemoria` atribui um número sequencial ao guardar cada lançamento, impede que a identidade seja atribuída novamente e oferece `adicionar`, `obter`, `listar` e `listar_por_periodo`. O serviço de importação recebe `RepositorioLancamento` pelo construtor, guarda nele os lançamentos importados e consulta o período pedido antes de montar o extrato. `montar_aplicacao()` configura a implementação em memória.

A consulta mais importante para este sistema é `listar_por_periodo(inicio, fim)`, pois o fechamento e o extrato são mensais. Ela pertence ao contrato do repositório: a consulta descreve quais lançamentos queremos no domínio e evita que o serviço conheça ou filtre a coleção diretamente. Não foi criada uma consulta por conta porque `Lancamento` não tem relação com uma conta específica no modelo atual. `Conta` também não recebeu ID nesta etapa: os lançamentos são as entidades importadas e consultadas por período.

Os testes do repositório usam uma fixture tipada pela interface `RepositorioLancamento`; os testes cobrem identidade, busca, listagem e período, inclusive casos de erro. A implementação guarda dados apenas enquanto o programa está aberto; a persistência em arquivo ou banco fica para a etapa seguinte.

## Módulo 5 — Capítulo 17: persistência SQLite

`RepositorioLancamentoSQLite` implementa o mesmo contrato de `RepositorioLancamentoMemoria`, usando a biblioteca `sqlite3` do Python. O esquema fica em `financeiro/infraestrutura/esquema_sqlite.py`, e a conexão é recebida pelo repositório. Na etapa do Capítulo 17, a raiz de composição configurava o SQLite; no Capítulo 19 ela passa a escolher entre memória e SQLite.

A tabela `lancamento` guarda descrição, valor, data, nome e tipo da categoria. A data é salva como texto ISO (`AAAA-MM-DD`), que permite comparar períodos com `BETWEEN`. Como `Lancamento` não referencia uma `Conta`, não há um relacionamento com conta para persistir. A categoria é salva como texto, incluindo nome e tipo, porque o lançamento já possui uma categoria com esses dados e o modelo não define um cadastro compartilhado de categorias. O valor usa `REAL` para manter o padrão `float` utilizado no restante do curso; sistemas financeiros reais devem considerar centavos inteiros ou `Decimal` para evitar diferenças de arredondamento.

Os testes de contrato agora rodam com os repositórios em memória e SQLite. Eles comparam os dados do lançamento, sem exigir que `obter` devolva a mesma instância: o SQLite reconstrói um novo objeto a partir das linhas. Um teste adicional fecha e reabre a conexão de um arquivo temporário para confirmar que os lançamentos e seus IDs continuam disponíveis após o reinício. O serviço de importação não precisou ser alterado; só a implementação montada em `composicao.py` mudou.

## Módulo 5 — Capítulo 18: casos de uso e camadas

O pacote foi organizado em três camadas. `financeiro/dominio/` contém entidades, regras e o contrato `RepositorioLancamento`. `financeiro/aplicacao/` contém os casos de uso e os contratos de leitura e exportação. `financeiro/infraestrutura/` contém os repositórios em memória e SQLite, leitores de arquivos, exportadores e o esquema do banco. `financeiro/composicao.py` fica fora das camadas e monta o sistema com SQLite e exportação CSV. A classificação mais delicada foi a de `Leitor` e `ExportadorRelatorio`: seus contratos ficam na aplicação, que precisa deles para coordenar as tarefas; as classes que leem e gravam arquivos ficam na infraestrutura, pois conversam com o sistema externo.

O antigo `ServicoImportacao`, que coordenava várias intenções em uma só classe, foi dividido em `ImportarExtrato`, `GerarRelatorioMensal` e `RegistrarLancamento`. Cada caso de uso recebe apenas os colaboradores de que precisa. Para importar, o leitor é passado a `ImportarExtrato.executar(caminho, leitor)`; assim, a aplicação depende do contrato `Leitor`, enquanto a escolha entre CSV, JSON ou um formato bancário fica com quem monta ou chama o sistema. O relatório é gerado separadamente por `GerarRelatorioMensal.executar(mes, ano, caminho)`.

Na primeira análise das dependências, encontramos **uma violação**: o serviço antigo, que era aplicação, importava fábricas concretas de leitores e o exportador de infraestrutura. A solução foi deixar os contratos `Leitor` e `ExportadorRelatorio` na aplicação e mover suas implementações para a infraestrutura. O teste `tests/test_arquitetura.py` verifica as duas regras do capítulo: o domínio não importa aplicação nem infraestrutura, e a aplicação não importa infraestrutura. Os testes também acompanham a organização, em `tests/dominio/`, `tests/aplicacao/` e `tests/infraestrutura/`.

## Módulo 5 — Capítulo 19: inversão de dependências

As abstrações ficaram do lado de quem as usa: `RepositorioLancamento` permanece no domínio; os contratos `Leitor` e `ExportadorRelatorio` ficam na aplicação. As implementações concretas (leitores de arquivo, exportadores e repositórios) ficam na infraestrutura e dependem desses contratos. O domínio não importa `sqlite3`, leitores ou exportadores.

`montar_aplicacao(armazenamento, caminho_banco)` agora permite escolher `"memoria"` ou `"sqlite"`, sem mudar nenhum caso de uso. O padrão é SQLite em memória (`:memory:`); para persistir entre execuções, passe o caminho de um arquivo, por exemplo `montar_aplicacao("sqlite", "financeiro.db")`. A escolha de armazenamento é responsabilidade da raiz de composição, não do domínio ou da aplicação.

O teste parametrizado executa o mesmo fluxo de importação e geração de relatório com as duas configurações. O teste de arquitetura também confirma que a infraestrutura só aponta para aplicação e domínio, que `sqlite3` não aparece no domínio e que `composicao.py` é o único módulo fora das três camadas. Depois da separação do Capítulo 18, essa verificação não encontrou outra dependência em direção errada. O item que exigiu mais cuidado foi decidir onde manter os contratos: eles ficam junto da camada que os chama, enquanto os formatos e o banco ficam na infraestrutura.

## Entrega da Quarta Parte — respostas

1. **Consultas do repositório:** além de `obter` e `listar`, `listar_por_periodo(inicio, fim)` atende ao fechamento mensal. A consulta faz parte do contrato porque expressa uma necessidade do domínio e evita que o caso de uso conheça a implementação ou filtre os dados por conta própria.
2. **O que não persistimos:** nesta etapa, somente os lançamentos importados são gravados. `Conta`, `Orcamento`, `Aplicacao`, `Cupom` e `Liquidacao` não são persistidos porque não fazem parte do fluxo de importação e relatório mensal que este repositório atende. A categoria não tem tabela própria: seu nome e tipo são gravados junto ao lançamento, pois o modelo atual não possui um cadastro compartilhado de categorias nem uma relação entre lançamento e conta.
3. **Diferença entre memória e SQLite:** a expectativa de que `obter(id)` devolvesse a mesma instância adicionada funcionava em memória, mas não se aplica ao SQLite, que reconstrói um novo objeto a partir dos dados gravados. Isso mostrou que a identidade da instância não deve fazer parte do contrato; o contrato verifica o ID e os dados do lançamento. O teste de contrato foi ajustado para comparar esses valores.
4. **Arquitetura e ORM:** na primeira análise das dependências foi encontrada uma violação, corrigida movendo os contratos de leitura e exportação para a aplicação e mantendo suas implementações na infraestrutura. Se o armazenamento mudar para um ORM, mudam as implementações e o mapeamento dentro de `financeiro/infraestrutura/`, as dependências do projeto e a escolha em `financeiro/composicao.py`. O domínio, os casos de uso, os contratos e a suíte de contrato devem continuar iguais; os testes de arquitetura podem ganhar uma regra para impedir imports do ORM no domínio.

## Módulo 6 — Capítulo 20: Observer para lançamentos

`RegistrarLancamento` agora é o sujeito do Observer: mantém observadores, permite adicioná-los e removê-los e os notifica depois de persistir o lançamento. `ObservadorDeLancamento` é o contrato da aplicação. `AlertarOrcamentoExcedido` reage a despesas e registra um alerta quando o gasto mensal da categoria cruza o limite de um `Orcamento`. A raiz de composição recebe a lista opcional de orçamentos e inscreve esse observador; `RegistrarLancamento` não conhece a regra de orçamento.

O observador recebe `Lancamento` em `atualizar`, que já contém valor, data e categoria. Ele também recebe no construtor o repositório e os orçamentos, pois precisa consultar os gastos daquele mês e comparar com os limites. Não há um saldo de categoria guardado separadamente: os totais são calculados a partir dos lançamentos registrados.

Na etapa do Observer, um teste mostrou que uma exceção interrompia as reações seguintes, embora o lançamento permanecesse registrado. A política atual para eventos, descrita no Capítulo 22, registra a falha e continua a entrega quando a aplicação configura o callback.

## Módulo 6 — Capítulo 21: eventos de domínio

`RegistrarLancamento` agora publica `LancamentoRegistrado` depois de persistir o lançamento. O evento é uma `dataclass(frozen=True)` e carrega somente o ID. Como lançamentos são persistidos, cada manipulador consulta o repositório para obter os dados atuais; isso evita transportar uma entidade mutável dentro de um fato imutável. O barramento é uma porta da aplicação e `BarramentoEmMemoria` entrega os eventos sincronamente aos manipuladores inscritos no tipo exato.

O alerta de orçamento passou de observador a manipulador de `LancamentoRegistrado`. `RegistrarAuditoria` é um segundo manipulador, ligado pela raiz de composição sem mudar o caso de uso. A escolha de armazenamento da auditoria é uma lista em memória nesta etapa. Os testes cobrem publicação após o registro, imutabilidade do evento, entrega pelo tipo exato, reações com memória e SQLite e o comportamento quando um manipulador falha. Sem callback, o barramento repassa a exceção; com o callback configurado pela composição, registra a falha e continua para os próximos manipuladores.

## Módulo 6 — Capítulo 22: colocando o sistema para rodar

A camada `financeiro/entrada` contém os adaptadores de terminal: o cenário fixo e o menu interativo. Ela depende dos casos de uso e do domínio, sem conhecer a infraestrutura; as regras de arquitetura verificam que a entrada não importa infraestrutura e que as camadas internas não importam a entrada. `ListarLancamentos`, `ListarAlertasOrcamento` e `ListarAuditoria` disponibilizam as consultas ao menu como casos de uso. O menu recebe funções de entrada e saída, encaminha as ações aos casos de uso e mostra mensagens simples para opções ou dados inválidos.

Cada lançamento começa como `Pendente`. Só lançamentos pendentes podem passar para `Conciliado` ou `Cancelado`; esses dois estados encerram o fluxo atual. Os casos de uso de conciliação e cancelamento persistem a mudança pelo contrato do repositório. Lançamentos cancelados ficam no histórico, mas não afetam saldo, fechamento nem total de orçamento. A migração do esquema SQLite adiciona a coluna de situação aos bancos criados antes desta mudança.

O ponto de início é `main.py`. Por padrão ele executa um cenário que registra salário, aluguel e mercado, ultrapassando o orçamento de Moradia. Para iniciar o menu use `python main.py menu`; é possível escolher `--armazenamento memoria` ou `--armazenamento sqlite` e informar `--banco caminho.db` para persistir lançamentos entre execuções. Por padrão, SQLite usa `:memory:`. O menu permite registrar, listar, conciliar e cancelar lançamentos, gerar relatório mensal, consultar alertas e ver auditoria.

O barramento pode receber um callback de falha. Na composição normal, a falha do alerta é escrita na auditoria em memória e avisada pelo logger `financeiro`; depois, o barramento continua para os próximos manipuladores. A aplicação que iniciar o sistema deve acompanhar as mensagens de log e as entradas de auditoria. Isso não desfaz nem torna atômico o lançamento já persistido. O teste de integração confirma que a falha ao verificar orçamento não impede o manipulador de auditoria de registrar o lançamento.

SQLite persiste somente os lançamentos, incluindo os dados de categoria e a situação (`Pendente`, `Conciliado` ou `Cancelado`). Orçamentos, hierarquia de categorias, alertas, auditoria e histórico de eventos existem apenas durante a execução atual. Para mantê-los entre execuções, seriam necessárias tabelas e operações de repositório para esses dados, além de carregá-los na raiz de composição. O cenário é um exemplo único e fixo; a lógica de negócio permanece nos casos de uso e no domínio.

## Módulo 6 — Capítulo 23: Composite para categorias financeiras

**Dor encontrada:** as categorias eram planas e `AlertarOrcamentoExcedido` comparava seus nomes diretamente. Isso impedia definir um orçamento para “Moradia” e somar nele despesas registradas em “Aluguel” e “Condominio”.

**Escolha e adaptação:** `CategoriaFinanceira` define a interface comum; `Categoria` é uma folha e `CategoriaComposta` guarda folhas ou outros grupos. O método `contem` percorre os grupos para verificar se um lançamento pertence a um orçamento. O alerta usa essa mesma interface para somar os gastos de todas as subcategorias. Os lançamentos continuam associados a categorias simples, enquanto os orçamentos podem usar grupos. O cenário de `main.py` demonstra um orçamento “Moradia” composto por “Aluguel” e “Condominio”.

**Pesquisa e alternativa:** usamos a descrição do Composite no [Capítulo 23 do material](https://eduardo-da-silva.github.io/poo2/modulo6/capitulo23/) e a referência do [Refactoring.Guru](https://refactoring.guru/design-patterns/composite): folhas e grupos compartilham uma interface para que o código cliente trate ambos de forma uniforme. Adaptamos a árvore ao domínio de categorias e ao cálculo do orçamento. Consideramos Chain of Responsibility para classificar lançamentos, mas o fluxo atual ainda não tem uma série de regras de classificação independentes que justifique uma corrente.

**Testes e custo:** os testes verificam inclusão direta e aninhada, cópia da lista de filhas, rejeição de tipos diferentes e cálculo de um orçamento que ultrapassa o limite ao somar “Aluguel” e “Condominio”, com os repositórios em memória e SQLite. O padrão acrescenta uma interface, uma classe composta e uma travessia recursiva; essa complexidade só se justifica enquanto a hierarquia for útil. A estrutura pai/filho ainda não é persistida: para manter a árvore entre reinícios, o banco precisará armazenar as categorias e a relação com a categoria pai, e a composição deverá reconstruí-la.

## Entrega Final — decisões do projeto

1. **Padrões usados e problemas resolvidos:** Strategy separa as regras variáveis de rendimento, correção, desconto e tarifa. As fábricas concentram a escolha de leitores e a criação de relatórios em formatos diferentes. Injeção de dependências e a raiz de composição evitam que os serviços criem seus colaboradores. Repository e Data Mapper separam os casos de uso do SQLite. Ports & Adapters mantém entradas e detalhes externos fora das regras de negócio. Observer/Publish-Subscribe permitem acrescentar alertas e auditoria sem colocar essas reações dentro de `RegistrarLancamento`. Composite permite agrupar categorias e somar despesas de subcategorias.
2. **Padrões considerados e recusados:** State não foi aplicado ao ciclo do lançamento porque as transições atuais são poucas e simples; métodos no próprio domínio deixam as regras mais diretas. Chain of Responsibility para categorização automática não foi escolhido porque o projeto ainda não tem uma sequência de regras de classificação. Command com handler não traz benefício atual: não há fila, histórico de comandos nem opção de desfazer. Builder também seria excesso para as entidades atuais, que têm poucos parâmetros obrigatórios. Para o bônus, Chain of Responsibility foi a alternativa considerada e descartada em favor de Composite, pois a hierarquia de categorias já responde a uma necessidade concreta.
3. **Fatos anunciados:** `LancamentoRegistrado` informa que um lançamento foi persistido. O evento é imutável e leva o ID, não o objeto mutável; cada manipulador consulta o repositório. Ainda não publicamos um evento de orçamento excedido porque o alerta é tratado como reação ao registro, sem outros consumidores que precisem desse fato.
4. **Falha de uma reação:** a aplicação isola falhas de manipuladores, grava uma mensagem na auditoria em memória e emite um aviso pelo logger (ou pelo callback configurado). O barramento continua com os próximos manipuladores. O lançamento já gravado não é desfeito. Como auditoria é apenas memória, o aviso de log é o registro que pode sobreviver ao encerramento do processo.
5. **Atomicidade:** cada inclusão ou atualização de situação no SQLite é executada em uma transação curta do próprio repositório. A gravação do lançamento e a execução das reações não formam uma única transação: se a reação falha, o lançamento permanece. Se o sistema exigir entrega garantida do evento junto com o lançamento, uma evolução possível é gravar o fato numa tabela de saída na mesma transação (outbox) e publicá-lo depois.
6. **Dados não persistidos e ORM:** o SQLite guarda lançamentos, situação e os dados de categoria simples. Configuração de orçamentos, a hierarquia de categorias, alertas, auditoria e histórico de eventos não ficam no banco; para persistir isso, seriam necessárias tabelas e relações, incluindo a categoria pai, e a composição teria de carregar esses dados ao iniciar. Um ORM faria sentido quando o mapeamento e as consultas dessas relações deixassem de ser simples de manter manualmente; por enquanto, o mapeamento explícito cabe no projeto.
7. **Interface:** o menu foi escolhido para registrar e consultar dados durante uma demonstração; o cenário fixo também torna o fluxo reproduzível. Ambos ficam em `financeiro/entrada` e chamam casos de uso, sem importar infraestrutura. Trocar o menu por uma API REST mudaria a camada de entrada e a seleção em `main.py`; domínio e casos de uso poderiam continuar iguais.
8. **Mensageria externa:** a troca do barramento em memória por uma fila mudaria o adaptador de barramento na infraestrutura, sua configuração em `composicao.py` e as dependências necessárias. O evento de domínio e os manipuladores poderiam permanecer iguais se a nova implementação mantivesse o contrato síncrono atual. Retentativas, confirmação de recebimento e execução assíncrona exigiriam rever também esse contrato e a forma de lidar com falhas.
9. **O que faríamos diferente desde o início:** definiríamos primeiro quais dados são centrais e persistidos e como contas e categorias se relacionam aos lançamentos. Para valores monetários, consideraríamos centavos inteiros ou `Decimal` antes de construir os cálculos. Manteríamos os testes de contrato, arquitetura e casos de uso desde as primeiras etapas.

**Demonstração da persistência pelo programa:** execute `python main.py menu --armazenamento sqlite --banco financeiro.db`, registre um lançamento, concilie-o e encerre. Execute o mesmo comando novamente e escolha “Listar lançamentos”; o lançamento e sua situação continuam disponíveis no arquivo SQLite.

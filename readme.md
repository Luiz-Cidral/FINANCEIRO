# Projeto Sistema Financeiro - POO II

## Decisões de Projeto (Módulo 2)

### 1. Cópia vs. Referência no Fechamento
**Decisão:** Utilizou-se **cópia rasa (`list(lancamentos)`)** tanto no construtor da classe `Fechamento` quanto no retorno da `@property lancamentos`.
**Justificativa:** Garantir o princípio do **encapsulamento**. Se mantivéssemos a referência original da lista enviada por fora, qualquer mutação (como `.append()` ou `.clear()`) alteraria o fechamento de forma indevida. Com a cópia, o estado do `Fechamento` fica imutável e protegido contra efeitos colaterais externos.

### 2. Modelagem da Conciliação (Classe própria vs. Método)
**Decisão:** A `Conciliacao` foi modelada como uma **classe separada**.
**Justificativa:** A classe `Fechamento` tem a responsabilidade de consolidar receitas e despesas de um único conjunto de lançamentos, enquanto a `Conciliacao` tem a responsabilidade de verificar a invariante contábil de equivalência entre dois grupos de movimentações (débitos vs. créditos). Isolá-la em uma classe própria evita o acoplamento e facilita a escrita de testes dedicados.

### 3. Tratamento de Exceções e Casos Limite
* **Sem Lançamentos no Período:** Ao tentar gerar um `Extrato` de um fechamento vazio, o sistema lança um `ValueError("Nao e possivel gerar extrato sem lancamentos no periodo")`, pois um extrato estatístico sem movimentações invalida as métricas do relatório.
* **Conciliação não Bate:** O método `Conciliacao.validar()` lança uma exceção `ValueError` detalhada com o saldo final de cada lado, impedindo que uma transação inconsistente seja efetivada no sistema.


## Decisões de Projeto (Módulo 3 - Estratégias)

### 1. Interface única ou separadas?
**Decisão:** As estratégias de rendimento, juros e correção monetária reaproveitam a **mesma interface** `EstrategiaCalculo`
**Justificativa:** Todos esses três conceitos têm a mesma assinatura estrutural: recebem um valor inicial e uma quantidade de meses (ou período) e retornam um acréscimo financeiro. Separar em três interfaces diferentes (`EstrategiaJuros`, `EstrategiaCorrecao`, etc.) geraria duplicação sem necessidade. 

### 2. Onde a estratégia é guardada?
**Decisão:** A estratégia escolhida é passada no construtor da entidade `Aplicacao` e guardada como um **atributo de instância** (`self._estrategia`).
**Justificativa:** O rendimento ou a taxa de juros de um investimento faz parte da própria natureza daquele contrato. Se o usuário quiser consultar o saldo projetado várias vezes em diferentes telas do sistema, ele não deve precisar injetar a regra da poupança ou do CDB a cada chamada. A aplicação já deve saber como ela mesma rende.

### 3. Extensibilidade (Open/Closed Principle)
**Decisão:** O sistema agora está aberto para extensão e fechado para modificação.
**Justificativa:** Se a partir de amanhã o sistema financeiro precisar suportar um novo tipo de regra — por exemplo, uma **Taxa de Juros Composta Variável** atrelada à Selic ou uma **Multa de Atraso Fixa**, basta criar uma nova classe que implemente o método `calcular_acrescimo` da `EstrategiaCalculo`. Não será necessário alterar nenhum `if/elif` dentro das classes `Aplicacao`, `Conta` ou `Fechamento`.
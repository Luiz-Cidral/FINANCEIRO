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
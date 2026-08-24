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
* **Sem Lançamentos no Período:** Ao tentar gerar um `Extrato` de um fechamento vazio, o sistema lança um `ValueError("Nao e possivel gerar extrato sem lancamentos no periodo")`.
* 
* **Conciliação não Bate:** O método `Conciliacao.validar()` lança uma exceção `ValueError` detalhada com o saldo final de cada lado, impedindo que uma transação inconsistente seja efetivada no sistema.

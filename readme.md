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

## Módulo 3 — Capítulo 1: o problema dos rendimentos

### Análise aplicada ao projeto financeiro

O projeto atual ainda não possui classes ou métodos para investimentos e cálculo de rendimentos. As classes existentes (`Conta`, `Lancamento`, `Fechamento`, `Extrato`, `Conciliacao`, `Categoria` e `Orcamento`) cuidam de contas, receitas e despesas, consolidação e limites de gastos. Portanto, hoje não existe uma lógica de rendimento localizada em uma classe do sistema.

Se a funcionalidade fosse adicionada de forma direta dentro de uma única classe, essa classe poderia acabar contendo condições para cada tipo de investimento, por exemplo poupança, CDB pré-fixado e CDB pós-fixado. Um quarto tipo exigiria alterar esse método e acrescentar outra condição. Com o tempo, a classe reuniria regras diferentes, ficaria mais difícil de testar e qualquer mudança poderia afetar os cálculos existentes.

Na etapa do capítulo 8, esta foi somente a análise pedida: ainda não havia funcionalidade de investimentos nem solução com Strategy. A implementação desse padrão foi feita na etapa seguinte, conforme o capítulo 9.

## Capítulo 9 — Strategy para rendimentos

Foi criada a interface `EstrategiaRendimento`, com o método `calcular_rendimento(valor_aplicado)`, e duas implementações: `RendimentoPoupanca` e `RendimentoCDBPreFixado`. A classe `Aplicacao` recebe e guarda a estratégia no construtor; assim, cada aplicação usa seu próprio tipo de rendimento quando o método `calcular_rendimento()` é chamado.

As taxas são informadas como percentuais para um único período de cálculo. A implementação calcula somente o valor do rendimento, sem somá-lo ao valor aplicado e sem capitalização. A decisão de guardar a estratégia na `Aplicacao` foi escolhida porque o tipo da aplicação determina como seu rendimento é calculado.

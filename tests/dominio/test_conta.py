import pytest
from datetime import date
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.conta import Conta


class TestConta:

    def setup_method(self) -> None:
        self.cat_receita = Categoria("Salário", "Receita")
        self.cat_despesa = Categoria("Alimentação", "Despesa")
        self.conta = Conta("Banco Itaú", saldo_inicial=1000.0)

    def test_cria_conta_com_saldo_inicial(self) -> None:
        assert self.conta.nome == "Banco Itaú"
        assert self.conta.saldo_inicial == 1000.0
        assert self.conta.calcular_saldo() == 1000.0

    def test_adicionar_lancamento_atualiza_saldo(self) -> None:
        deposito = Lancamento("Salário", 2000.0, date.today(), self.cat_receita)
        saque = Lancamento("Mercado", 300.0, date.today(), self.cat_despesa)

        self.conta.adicionar_lancamento(deposito)
        self.conta.adicionar_lancamento(saque)

        assert self.conta.calcular_saldo() == 2700.0  # 1000 + 2000 - 300

    def test_remover_lancamento_recalcula_saldo(self) -> None:
        deposito = Lancamento("Salário", 2000.0, date.today(), self.cat_receita)
        self.conta.adicionar_lancamento(deposito)
        assert self.conta.calcular_saldo() == 3000.0

        self.conta.remover_lancamento(deposito)
        assert self.conta.calcular_saldo() == 1000.0

    def test_lancamento_cancelado_nao_altera_saldo(self) -> None:
        deposito = Lancamento("Compra", 300.0, date.today(), self.cat_despesa)
        deposito.cancelar()
        self.conta.adicionar_lancamento(deposito)

        assert self.conta.calcular_saldo() == 1000.0

    def test_encapsulamento_lista_lancamentos(self) -> None:
        deposito = Lancamento("Salário", 2000.0, date.today(), self.cat_receita)
        self.conta.adicionar_lancamento(deposito)

        copia_lista = self.conta.lancamentos
        copia_lista.clear()  # Tenta apagar a lista retornada por fora

        assert len(self.conta.lancamentos) == 1  # A lista interna continua intacta

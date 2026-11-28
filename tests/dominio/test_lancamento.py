import pytest
from datetime import date
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento


class TestLancamento:

    def setup_method(self) -> None:
        self.cat_receita = Categoria("Salário", "Receita")
        self.cat_despesa = Categoria("Moradia", "Despesa")

    def test_cria_lancamento_com_sucesso(self) -> None:
        lancamento = Lancamento("Salário Empresa", 3000.0, date.today(), self.cat_receita)
        assert lancamento.id is None
        assert lancamento.descricao == "Salário Empresa"
        assert lancamento.valor == 3000.0
        assert lancamento.data == date.today()
        assert lancamento.categoria is self.cat_receita

    def test_atribuir_id_so_pode_ser_feito_uma_vez(self) -> None:
        lancamento = Lancamento("Salario", 3000.0, date.today(), self.cat_receita)

        lancamento.atribuir_id(1)

        assert lancamento.id == 1
        with pytest.raises(ValueError, match="Lancamento ja possui identidade"):
            lancamento.atribuir_id(2)

    def test_id_deve_ser_maior_que_zero(self) -> None:
        lancamento = Lancamento("Salario", 3000.0, date.today(), self.cat_receita)

        with pytest.raises(ValueError, match="Id deve ser maior que zero"):
            lancamento.atribuir_id(0)

    def test_lancamento_valor_zero_ou_negativo_lanca_excecao(self) -> None:
        with pytest.raises(ValueError):
            Lancamento("Aluguel", 0.0, date.today(), self.cat_despesa)
        
        with pytest.raises(ValueError):
            Lancamento("Aluguel", -500.0, date.today(), self.cat_despesa)

    def test_obter_valor_liquido_receita_retorna_positivo(self) -> None:
        lanc = Lancamento("Bonus", 500.0, date.today(), self.cat_receita)
        assert lanc.obter_valor_liquido() == 500.0

    def test_obter_valor_liquido_despesa_retorna_negativo(self) -> None:
        lanc = Lancamento("Aluguel", 1200.0, date.today(), self.cat_despesa)
        assert lanc.obter_valor_liquido() == -1200.0

    def test_lancamento_pendente_pode_ser_conciliado(self) -> None:
        lancamento = Lancamento("Compra", 100.0, date.today(), self.cat_despesa)

        lancamento.conciliar()

        assert lancamento.situacao == "Conciliado"

    def test_lancamento_pendente_pode_ser_cancelado(self) -> None:
        lancamento = Lancamento("Compra", 100.0, date.today(), self.cat_despesa)

        lancamento.cancelar()

        assert lancamento.situacao == "Cancelado"
        assert lancamento.obter_valor_liquido() == 0.0

    def test_lancamento_conciliado_nao_pode_ser_cancelado(self) -> None:
        lancamento = Lancamento("Compra", 100.0, date.today(), self.cat_despesa)
        lancamento.conciliar()

        with pytest.raises(ValueError, match="Somente lancamentos pendentes podem ser cancelados"):
            lancamento.cancelar()

    def test_lancamento_cancelado_nao_pode_ser_conciliado(self) -> None:
        lancamento = Lancamento("Compra", 100.0, date.today(), self.cat_despesa)
        lancamento.cancelar()

        with pytest.raises(ValueError, match="Somente lancamentos pendentes podem ser conciliados"):
            lancamento.conciliar()

    def test_situacao_invalida_nao_e_aceita(self) -> None:
        with pytest.raises(ValueError, match="Situacao de lancamento invalida"):
            Lancamento("Compra", 100.0, date.today(), self.cat_despesa, "Pago")

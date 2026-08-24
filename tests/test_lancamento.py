import pytest
from datetime import date
from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento


class TestLancamento:

    def setup_method(self) -> None:
        self.cat_receita = Categoria("Salário", "Receita")
        self.cat_despesa = Categoria("Moradia", "Despesa")

    def test_cria_lancamento_com_sucesso(self) -> None:
        lancamento = Lancamento("Salário Empresa", 3000.0, date.today(), self.cat_receita)
        assert lancamento.descricao == "Salário Empresa"
        assert lancamento.valor == 3000.0
        assert lancamento.data == date.today()
        assert lancamento.categoria is self.cat_receita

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
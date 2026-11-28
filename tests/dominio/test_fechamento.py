import pytest
from datetime import date
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.fechamento import Fechamento


class TestFechamento:

    def setup_method(self) -> None:
        self.cat_rec = Categoria("Salário", "Receita")
        self.cat_desp = Categoria("Aluguel", "Despesa")

        self.l1 = Lancamento("Salário", 3000.0, date(2026, 8, 1), self.cat_rec)
        self.l2 = Lancamento("Aluguel", 1200.0, date(2026, 8, 5), self.cat_desp)

    def test_fechamento_calcula_totais_corretamente(self) -> None:
        fechamento = Fechamento(8, 2026, [self.l1, self.l2])

        assert fechamento.total_receitas == 3000.0
        assert fechamento.total_despesas == 1200.0
        assert fechamento.resultado_periodo == 1800.0

    def test_fechamento_com_mes_invalido_lanca_excecao(self) -> None:
        with pytest.raises(ValueError):
            Fechamento(13, 2026, [self.l1])

    def test_fechamento_ignora_lancamento_cancelado(self) -> None:
        lancamento_cancelado = Lancamento(
            "Compra cancelada", 200.0, date(2026, 8, 6), self.cat_desp
        )
        lancamento_cancelado.cancelar()

        fechamento = Fechamento(8, 2026, [self.l1, self.l2, lancamento_cancelado])

        assert fechamento.total_despesas == 1200.0
        assert len(fechamento.lancamentos) == 2

import pytest
from datetime import date
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.fechamento import Fechamento
from financeiro.dominio.extrato import Extrato


class TestExtrato:

    def setup_method(self) -> None:
        self.cat_rec = Categoria("Vendas", "Receita")
        self.cat_desp = Categoria("Frete", "Despesa")

        self.l1 = Lancamento("Venda produto", 1000.0, date(2026, 8, 5), self.cat_rec)
        self.l2 = Lancamento("Envio frete", 100.0, date(2026, 8, 6), self.cat_desp)
        self.fechamento = Fechamento(8, 2026, [self.l1, self.l2])

    def test_gerar_resumo_extrato_sucesso(self) -> None:
        extrato = Extrato(8, 2026, self.fechamento)
        resumo = extrato.gerar_resumo()

        assert resumo["periodo"] == "08/2026"
        assert resumo["total_lancamentos"] == 2
        assert resumo["total_creditos"] == 1000.0
        assert resumo["total_debitos"] == 100.0
        assert resumo["saldo_final"] == 900.0

    def test_extrato_com_periodo_divergente_do_fechamento_lanca_erro(self) -> None:
        with pytest.raises(ValueError):
            Extrato(9, 2026, self.fechamento)  # Mês 9 não bate com o mês 8 do fechamento

    def test_extrato_com_fechamento_vazio_lanca_erro(self) -> None:
        fechamento_vazio = Fechamento(8, 2026, [])
        extrato = Extrato(8, 2026, fechamento_vazio)

        with pytest.raises(ValueError) as exc_info:
            extrato.gerar_resumo()
        
        assert "Nao e possivel gerar extrato sem lancamentos" in str(exc_info.value)
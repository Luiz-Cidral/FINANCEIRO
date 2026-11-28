import pytest
from datetime import date
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.conciliacao import Conciliacao


class TestConciliacao:

    def setup_method(self) -> None:
        self.cat_rec = Categoria("Transferência", "Receita")
        self.cat_desp = Categoria("Transferência", "Despesa")

    def test_conciliacao_sucesso_quando_totais_batem(self) -> None:
        debito = Lancamento("Transf Enviada", 500.0, date.today(), self.cat_desp)
        credito = Lancamento("Transf Recebida", 500.0, date.today(), self.cat_rec)

        conciliacao = Conciliacao([debito], [credito])
        assert conciliacao.validar() is True

    def test_conciliacao_falha_quando_totais_nao_batem(self) -> None:
        debito = Lancamento("Transf Enviada", 500.0, date.today(), self.cat_desp)
        credito = Lancamento("Transf Recebida", 450.0, date.today(), self.cat_rec)

        conciliacao = Conciliacao([debito], [credito])
        with pytest.raises(ValueError) as exc_info:
            conciliacao.validar()
        
        assert "Conciliacao falhou" in str(exc_info.value)
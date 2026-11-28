import pytest

from financeiro.dominio.estrategia_correcao import CorrecaoINPC, CorrecaoIPCA


class TestEstrategiaCorrecaoMonetaria:

    def test_correcao_ipca_calcula_valor_corrigido(self) -> None:
        estrategia = CorrecaoIPCA(taxa_mensal=1.0)

        assert estrategia.calcular_valor_corrigido(valor=1000.0, tempo=3) == pytest.approx(1030.301)

    def test_correcao_inpc_calcula_valor_corrigido(self) -> None:
        estrategia = CorrecaoINPC(taxa_mensal=0.5)

        assert estrategia.calcular_valor_corrigido(valor=1000.0, tempo=2) == pytest.approx(1010.025)

    def test_taxa_negativa_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Taxa mensal nao pode ser negativa"):
            CorrecaoIPCA(taxa_mensal=-1.0)

        with pytest.raises(ValueError, match="Taxa mensal nao pode ser negativa"):
            CorrecaoINPC(taxa_mensal=-1.0)

    def test_valor_invalido_lanca_excecao(self) -> None:
        estrategia = CorrecaoIPCA(taxa_mensal=1.0)

        with pytest.raises(ValueError, match="Valor deve ser maior que zero"):
            estrategia.calcular_valor_corrigido(valor=0.0, tempo=1)

    def test_tempo_invalido_lanca_excecao(self) -> None:
        estrategia = CorrecaoINPC(taxa_mensal=0.5)

        with pytest.raises(ValueError, match="Tempo deve ser maior que zero"):
            estrategia.calcular_valor_corrigido(valor=1000.0, tempo=0)

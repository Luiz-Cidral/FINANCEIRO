import pytest

from financeiro.dominio.estrategia_rendimento import (
    RendimentoCDBPreFixado,
    RendimentoPoupanca,
)


class TestEstrategiaRendimento:

    def test_poupanca_calcula_juros_simples(self) -> None:
        estrategia = RendimentoPoupanca(taxa_mensal=1.0)

        assert estrategia.calcular_rendimento(valor_aplicado=1000.0, tempo=3) == 30.0

    def test_cdb_pre_fixado_calcula_juros_compostos(self) -> None:
        estrategia = RendimentoCDBPreFixado(taxa_contratada=1.0)

        assert estrategia.calcular_rendimento(valor_aplicado=1000.0, tempo=3) == pytest.approx(30.301)

    def test_taxa_negativa_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Taxa mensal nao pode ser negativa"):
            RendimentoPoupanca(taxa_mensal=-1.0)

        with pytest.raises(ValueError, match="Taxa contratada nao pode ser negativa"):
            RendimentoCDBPreFixado(taxa_contratada=-1.0)

    def test_valor_aplicado_invalido_lanca_excecao(self) -> None:
        estrategia = RendimentoPoupanca(taxa_mensal=1.0)

        with pytest.raises(ValueError, match="Valor aplicado deve ser maior que zero"):
            estrategia.calcular_rendimento(valor_aplicado=0.0, tempo=1)

    def test_tempo_invalido_lanca_excecao(self) -> None:
        estrategia = RendimentoCDBPreFixado(taxa_contratada=1.0)

        with pytest.raises(ValueError, match="Tempo deve ser maior que zero"):
            estrategia.calcular_rendimento(valor_aplicado=1000.0, tempo=0)

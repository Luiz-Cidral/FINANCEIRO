import pytest

from financeiro.dominio.estrategia_tarifa import TarifaFixa, TarifaGratisAcimaDe


class TestEstrategiaTarifa:

    def test_tarifa_fixa(self) -> None:
        assert TarifaFixa(5.0).calcular_tarifa(100.0) == 5.0

    def test_tarifa_gratis_a_partir_do_minimo(self) -> None:
        estrategia = TarifaGratisAcimaDe(valor_minimo=200.0, valor_tarifa=5.0)

        assert estrategia.calcular_tarifa(200.0) == 0.0
        assert estrategia.calcular_tarifa(300.0) == 0.0

    def test_cobra_tarifa_abaixo_do_minimo(self) -> None:
        estrategia = TarifaGratisAcimaDe(valor_minimo=200.0, valor_tarifa=5.0)

        assert estrategia.calcular_tarifa(150.0) == 5.0

    def test_tarifa_negativa_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Valor da tarifa nao pode ser negativo"):
            TarifaFixa(-1.0)

    def test_valor_minimo_negativo_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Valor minimo nao pode ser negativo"):
            TarifaGratisAcimaDe(valor_minimo=-1.0, valor_tarifa=5.0)

    def test_valor_negativo_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Valor nao pode ser negativo"):
            TarifaFixa(5.0).calcular_tarifa(-1.0)

        with pytest.raises(ValueError, match="Valor nao pode ser negativo"):
            TarifaGratisAcimaDe(valor_minimo=100.0, valor_tarifa=5.0).calcular_tarifa(-1.0)

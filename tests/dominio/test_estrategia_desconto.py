import pytest

from financeiro.dominio.estrategia_desconto import DescontoFixo, DescontoPercentual, SemDesconto


class TestEstrategiaDesconto:

    def test_sem_desconto_retorna_zero(self) -> None:
        assert SemDesconto().calcular_desconto(100.0) == 0.0

    def test_desconto_percentual_calcula_valor(self) -> None:
        assert DescontoPercentual(10).calcular_desconto(200.0) == 20.0

    def test_desconto_fixo_calcula_valor(self) -> None:
        assert DescontoFixo(25.0).calcular_desconto(100.0) == 25.0

    def test_desconto_fixo_nao_supera_valor(self) -> None:
        assert DescontoFixo(25.0).calcular_desconto(10.0) == 10.0

    def test_percentual_invalido_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Percentual deve estar entre zero e cem"):
            DescontoPercentual(101)

    def test_desconto_negativo_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Valor do desconto nao pode ser negativo"):
            DescontoFixo(-1.0)

    def test_valor_negativo_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Valor nao pode ser negativo"):
            DescontoPercentual(10).calcular_desconto(-1.0)

        with pytest.raises(ValueError, match="Valor nao pode ser negativo"):
            DescontoFixo(5.0).calcular_desconto(-1.0)

from datetime import date

import pytest

from financeiro.dominio.cupom import Cupom
from financeiro.dominio.estrategia_desconto import DescontoPercentual
from financeiro.dominio.estrategia_tarifa import TarifaFixa, TarifaGratisAcimaDe
from financeiro.dominio.liquidacao import Liquidacao


class TestLiquidacao:

    def test_calcula_valor_sem_cupom_e_sem_tarifa(self) -> None:
        liquidacao = Liquidacao(100.0, date(2026, 6, 1))

        assert liquidacao.calcular_valor_final() == 100.0

    def test_calcula_valor_com_tarifa_fixa(self) -> None:
        liquidacao = Liquidacao(100.0, date(2026, 6, 1))

        assert liquidacao.calcular_valor_final(estrategia_tarifa=TarifaFixa(5.0)) == 105.0

    def test_calcula_valor_com_cupom_e_tarifa(self) -> None:
        liquidacao = Liquidacao(200.0, date(2026, 6, 1))
        cupom = Cupom("DESCONTO10", date(2026, 1, 1), date(2026, 12, 31), DescontoPercentual(10))

        valor = liquidacao.calcular_valor_final(cupom=cupom, estrategia_tarifa=TarifaFixa(5.0))

        assert valor == 185.0

    def test_tarifa_gratis_considera_valor_apos_cupom(self) -> None:
        liquidacao = Liquidacao(200.0, date(2026, 6, 1))
        cupom = Cupom("DESCONTO10", date(2026, 1, 1), date(2026, 12, 31), DescontoPercentual(10))
        tarifa = TarifaGratisAcimaDe(valor_minimo=190.0, valor_tarifa=5.0)

        assert liquidacao.calcular_valor_final(cupom=cupom, estrategia_tarifa=tarifa) == 185.0

    def test_valor_invalido_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Valor da liquidacao deve ser maior que zero"):
            Liquidacao(0.0, date(2026, 6, 1))

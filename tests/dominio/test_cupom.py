from datetime import date

import pytest

from financeiro.dominio.cupom import Cupom
from financeiro.dominio.estrategia_desconto import DescontoPercentual


class TestCupom:

    def test_calcula_desconto_dentro_da_validade(self) -> None:
        cupom = Cupom("DESCONTO10", date(2026, 1, 1), date(2026, 12, 31), DescontoPercentual(10))

        assert cupom.calcular_desconto(200.0, date(2026, 6, 1)) == 20.0

    def test_datas_limite_da_validade_sao_aceitas(self) -> None:
        inicio = date(2026, 1, 1)
        fim = date(2026, 12, 31)
        cupom = Cupom("DESCONTO10", inicio, fim, DescontoPercentual(10))

        assert cupom.calcular_desconto(200.0, inicio) == 20.0
        assert cupom.calcular_desconto(200.0, fim) == 20.0

    def test_cupom_expirado_lanca_excecao(self) -> None:
        cupom = Cupom("DESCONTO10", date(2026, 1, 1), date(2026, 6, 30), DescontoPercentual(10))

        with pytest.raises(ValueError, match="Cupom fora do periodo de validade"):
            cupom.calcular_desconto(200.0, date(2026, 7, 1))

    def test_cupom_ainda_nao_valido_lanca_excecao(self) -> None:
        cupom = Cupom("DESCONTO10", date(2026, 4, 1), date(2026, 12, 31), DescontoPercentual(10))

        with pytest.raises(ValueError, match="Cupom fora do periodo de validade"):
            cupom.calcular_desconto(200.0, date(2026, 3, 31))

    def test_codigo_vazio_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Codigo do cupom nao pode ser vazio"):
            Cupom(" ", date(2026, 1, 1), date(2026, 12, 31), DescontoPercentual(10))

    def test_periodo_invalido_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Data final nao pode ser anterior a data inicial"):
            Cupom("DESCONTO10", date(2026, 12, 31), date(2026, 1, 1), DescontoPercentual(10))

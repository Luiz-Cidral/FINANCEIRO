import pytest

from financeiro.dominio.aplicacao import Aplicacao
from financeiro.dominio.estrategia_rendimento import RendimentoPoupanca


class TestAplicacao:

    def test_calcular_rendimento_com_estrategia_poupanca(self) -> None:
        estrategia = RendimentoPoupanca(taxa_mensal=1.0)
        aplicacao = Aplicacao(valor_aplicado=1000.0, estrategia=estrategia)

        assert aplicacao.valor_aplicado == 1000.0
        assert aplicacao.calcular_rendimento(tempo=3) == 30.0

    def test_valor_aplicado_invalido_lanca_excecao(self) -> None:
        estrategia = RendimentoPoupanca(taxa_mensal=1.0)

        with pytest.raises(ValueError, match="Valor aplicado deve ser maior que zero"):
            Aplicacao(valor_aplicado=0.0, estrategia=estrategia)

    def test_tempo_invalido_lanca_excecao(self) -> None:
        aplicacao = Aplicacao(
            valor_aplicado=1000.0,
            estrategia=RendimentoPoupanca(taxa_mensal=1.0),
        )

        with pytest.raises(ValueError, match="Tempo deve ser maior que zero"):
            aplicacao.calcular_rendimento(tempo=0)

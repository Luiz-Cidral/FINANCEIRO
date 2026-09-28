import pytest
from financeiro.estrategia_rendimento import RendimentoPoupanca, JurosSimples
from financeiro.aplicacao import Aplicacao

class TestEstrategias:
    def test_rendimento_poupanca_calcula_corretamente(self):
        estrategia = RendimentoPoupanca()
        # 1000 rendendo 0.5% por 2 meses: 1000 * 1.005^2 = 1010.025
        acrescimo = estrategia.calcular_acrescimo(1000.0, 2)
        assert round(acrescimo, 3) == 10.025

    def test_juros_simples_calcula_corretamente(self):
        estrategia = JurosSimples(0.10) # 10% ao mês
        # 1000 * 10% * 3 meses = 300
        acrescimo = estrategia.calcular_acrescimo(1000.0, 3)
        assert acrescimo == 300.0

class TestAplicacao:
    def test_aplicacao_calcula_saldo_projetado(self):
        estrategia = JurosSimples(0.10)
        aplicacao = Aplicacao("Empréstimo Amigo", 1000.0, estrategia)
        
        saldo_final = aplicacao.calcular_saldo_projetado(3)
        assert saldo_final == 1300.0 # 1000 originais + 300 de juros

    def test_aplicacao_valor_negativo_lanca_excecao(self):
        estrategia = RendimentoPoupanca()
        with pytest.raises(ValueError):
            Aplicacao("Teste", -500.0, estrategia)
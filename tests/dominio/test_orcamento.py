import pytest
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.orcamento import Orcamento


class TestOrcamento:

    def setup_method(self) -> None:
        self.cat_despesa = Categoria("Alimentação", "Despesa")
        self.cat_receita = Categoria("Salário", "Receita")

    def test_criar_orcamento_com_sucesso(self) -> None:
        orcamento = Orcamento(self.cat_despesa, limite_maximo=500.0)
        assert orcamento.categoria is self.cat_despesa
        assert orcamento.limite_maximo == 500.0

    def test_orcamento_com_limite_invalido_lanca_excecao(self) -> None:
        with pytest.raises(ValueError) as exc_info:
            Orcamento(self.cat_despesa, limite_maximo=0.0)
        assert "Limite maximo deve ser maior que zero" in str(exc_info.value)

        with pytest.raises(ValueError):
            Orcamento(self.cat_despesa, limite_maximo=-100.0)

    def test_orcamento_com_categoria_de_receita_lanca_excecao(self) -> None:
        with pytest.raises(ValueError) as exc_info:
            Orcamento(self.cat_receita, limite_maximo=1000.0)
        assert "Orcamentos so podem ser aplicados a categorias de Despesa" in str(exc_info.value)

    def test_excedeu_limite_retorna_true_quando_gasto_e_maior(self) -> None:
        orcamento = Orcamento(self.cat_despesa, limite_maximo=300.0)
        assert orcamento.excedeu_limite(total_gasto=350.0) is True

    def test_excedeu_limite_retorna_false_quando_gasto_e_menor_ou_igual(self) -> None:
        orcamento = Orcamento(self.cat_despesa, limite_maximo=300.0)
        assert orcamento.excedeu_limite(total_gasto=250.0) is False
        assert orcamento.excedeu_limite(total_gasto=300.0) is False
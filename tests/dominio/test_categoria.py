import pytest
from financeiro.dominio.categoria import Categoria


class TestCategoria:

    def test_cria_categoria_com_sucesso(self) -> None:
        cat = Categoria("Alimentação", "Despesa")
        assert cat.nome == "Alimentação"
        assert cat.tipo == "Despesa"

    def test_categoria_tipo_invalido_lanca_excecao(self) -> None:
        with pytest.raises(ValueError) as exc_info:
            Categoria("Investimento", "Outro")
        assert "Tipo deve ser 'Receita' ou 'Despesa'" in str(exc_info.value)

    def test_categoria_nome_vazio_lanca_excecao(self) -> None:
        with pytest.raises(ValueError):
            Categoria("   ", "Receita")

    def test_alterar_nome_com_sucesso(self) -> None:
        cat = Categoria("Alimentação", "Despesa")
        cat.alterar_nome("Mercado")
        assert cat.nome == "Mercado"

    def test_alterar_nome_vazio_lanca_excecao(self) -> None:
        cat = Categoria("Alimentação", "Despesa")
        with pytest.raises(ValueError):
            cat.alterar_nome("  ")
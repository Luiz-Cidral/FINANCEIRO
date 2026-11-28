import pytest
from financeiro.dominio.categoria import Categoria, CategoriaComposta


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

    def test_categoria_composta_encontra_categoria_filha(self) -> None:
        categoria = Categoria("Aluguel", "Despesa")
        grupo = CategoriaComposta("Moradia", "Despesa", [categoria])

        assert grupo.contem(categoria)
        assert grupo.categorias == [categoria]

    def test_categoria_composta_encontra_categoria_em_grupo_aninhado(self) -> None:
        mercado = Categoria("Mercado", "Despesa")
        alimentacao = CategoriaComposta("Alimentacao", "Despesa", [mercado])
        despesas = CategoriaComposta("Despesas", "Despesa", [alimentacao])

        assert despesas.contem(mercado)
        assert not despesas.contem(Categoria("Aluguel", "Despesa"))

    def test_categoria_composta_nao_aceita_filha_de_outro_tipo(self) -> None:
        with pytest.raises(ValueError, match="Todas as categorias do grupo devem ter o mesmo tipo"):
            CategoriaComposta("Moradia", "Despesa", [Categoria("Salario", "Receita")])

    def test_categoria_composta_protege_lista_de_filhas(self) -> None:
        categorias = [Categoria("Aluguel", "Despesa")]
        grupo = CategoriaComposta("Moradia", "Despesa", categorias)
        categorias.clear()

        assert len(grupo.categorias) == 1

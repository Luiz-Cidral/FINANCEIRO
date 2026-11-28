from datetime import date

from financeiro.composicao import montar_aplicacao
from financeiro.dominio.categoria import Categoria, CategoriaComposta
from financeiro.dominio.orcamento import Orcamento
from financeiro.entrada.cenario import executar_cenario
from financeiro.entrada.menu import MenuFinanceiro


def test_menu_registra_lista_e_consulta_alerta_com_entradas_simuladas():
    aplicacao = montar_aplicacao(
        "memoria", orcamentos=[Orcamento(Categoria("Moradia", "Despesa"), 100)]
    )
    respostas = iter([
        "1", "Aluguel", "120", "2026-08-01", "Moradia", "Despesa",
        "2", "4", "5", "0",
    ])
    saidas: list[str] = []

    MenuFinanceiro(aplicacao, lambda pergunta: next(respostas), saidas.append).executar()

    assert len(aplicacao.listar_lancamentos.executar()) == 1
    assert any("Aluguel" in texto for texto in saidas)
    assert any("orcamento" in texto.lower() and "excedido" in texto.lower() for texto in saidas)
    assert any("LancamentoRegistrado" in texto for texto in saidas)


def test_menu_mostra_erro_de_entrada_e_continua():
    aplicacao = montar_aplicacao("memoria")
    respostas = iter(["1", "Compra", "valor-invalido", "0"])
    saidas: list[str] = []

    MenuFinanceiro(aplicacao, lambda pergunta: next(respostas), saidas.append).executar()

    assert any(texto.startswith("Erro:") for texto in saidas)
    assert aplicacao.listar_lancamentos.executar() == []


def test_cenario_fixo_mostra_lancamentos_e_orcamento_excedido():
    aplicacao = montar_aplicacao(
        "memoria",
        orcamentos=[
            Orcamento(
                CategoriaComposta(
                    "Moradia",
                    "Despesa",
                    [Categoria("Aluguel", "Despesa"), Categoria("Condominio", "Despesa")],
                ),
                1000,
            )
        ],
    )
    saidas: list[str] = []

    executar_cenario(aplicacao, saidas.append)

    assert len(aplicacao.listar_lancamentos.executar()) == 3
    assert any("Salario" in texto for texto in saidas)
    assert any("Moradia" in texto and "excedido" in texto for texto in saidas)


def test_categoria_e_data_sao_aceitas_no_modelo():
    # Mantem um exemplo pequeno dos valores usados pela interface de entrada.
    assert Categoria("Moradia", "Despesa").tipo == "Despesa"
    assert date.fromisoformat("2026-08-01") == date(2026, 8, 1)

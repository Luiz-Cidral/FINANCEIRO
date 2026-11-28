import argparse
from collections.abc import Callable, Sequence

from financeiro.composicao import montar_aplicacao
from financeiro.dominio.categoria import Categoria, CategoriaComposta
from financeiro.dominio.orcamento import Orcamento
from financeiro.entrada.cenario import executar_cenario
from financeiro.entrada.menu import MenuFinanceiro


def main(
    argumentos: Sequence[str] | None = None,
    entrada: Callable[[str], str] = input,
    saida: Callable[[str], None] = print,
) -> None:
    parser = argparse.ArgumentParser(description="Sistema financeiro")
    parser.add_argument("modo", nargs="?", choices=["cenario", "menu"], default="cenario")
    parser.add_argument("--armazenamento", choices=["memoria", "sqlite"], default="sqlite")
    parser.add_argument("--banco", default=":memory:", help="Caminho do arquivo SQLite")
    parser.add_argument("--cenario", choices=["orcamento", "todos"], default="todos")
    opcoes = parser.parse_args(argumentos)

    categoria_moradia = CategoriaComposta(
        "Moradia",
        "Despesa",
        [Categoria("Aluguel", "Despesa"), Categoria("Condominio", "Despesa")],
    )
    orcamento = Orcamento(categoria_moradia, 1000.0)
    aplicacao = montar_aplicacao(opcoes.armazenamento, opcoes.banco, [orcamento])
    if opcoes.modo == "menu":
        MenuFinanceiro(aplicacao, entrada, saida).executar()
    else:
        executar_cenario(aplicacao, saida)


if __name__ == "__main__":
    main()

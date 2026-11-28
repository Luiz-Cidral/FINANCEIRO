from collections.abc import Callable
from datetime import date

from financeiro.aplicacao.sistema import AplicacaoFinanceira
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento


Saida = Callable[[str], None]


def executar_cenario(aplicacao: AplicacaoFinanceira, saida: Saida = print) -> None:
    """Executa um exemplo fixo com receitas, despesas e limite excedido."""
    lancamentos = [
        Lancamento("Salario", 4000.0, date(2026, 8, 1), Categoria("Renda", "Receita")),
        Lancamento("Aluguel", 1200.0, date(2026, 8, 5), Categoria("Aluguel", "Despesa")),
        Lancamento("Mercado", 450.0, date(2026, 8, 10), Categoria("Alimentacao", "Despesa")),
    ]
    saida("Cenario financeiro de demonstracao")
    for lancamento in lancamentos:
        aplicacao.registrar_lancamento.executar(lancamento)
        saida(
            f"Lancamento {lancamento.id}: {lancamento.descricao}, "
            f"R$ {lancamento.valor:.2f}, {lancamento.categoria.nome} "
            f"({lancamento.categoria.tipo})"
        )

    saida("Alertas de orcamento:")
    alertas = aplicacao.listar_alertas_orcamento.executar()
    if alertas:
        for alerta in alertas:
            saida(alerta)
    else:
        saida("Nenhum alerta.")
    saida(f"Total de lancamentos registrados: {len(aplicacao.listar_lancamentos.executar())}")

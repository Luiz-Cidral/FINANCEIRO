from datetime import date

from financeiro.composicao import montar_aplicacao
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.orcamento import Orcamento


class OrcamentoComFalha(Orcamento):
    def excedeu_limite(self, total_gasto: float) -> bool:
        raise RuntimeError("falha ao verificar orcamento")


def test_falha_de_alerta_e_registrada_e_os_proximos_manipuladores_rodam():
    mensagens: list[str] = []
    aplicacao = montar_aplicacao(
        "memoria",
        orcamentos=[OrcamentoComFalha(Categoria("Moradia", "Despesa"), 100)],
        registrar=mensagens.append,
    )
    lancamento = Lancamento(
        "Aluguel", 120, date(2026, 8, 1), Categoria("Moradia", "Despesa")
    )

    aplicacao.registrar_lancamento.executar(lancamento)

    encontrados = aplicacao.listar_lancamentos.executar()
    assert len(encontrados) == 1
    assert encontrados[0].id == lancamento.id
    assert encontrados[0].descricao == lancamento.descricao
    assert any("Falha no manipulador" in mensagem for mensagem in mensagens)
    assert any("falha ao verificar orcamento" in mensagem for mensagem in aplicacao.auditoria.entradas())
    assert any("LancamentoRegistrado" in mensagem for mensagem in aplicacao.auditoria.entradas())

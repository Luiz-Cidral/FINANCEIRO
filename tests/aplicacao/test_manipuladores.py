from datetime import date

from financeiro.aplicacao.manipuladores.alertar_orcamento_excedido import AlertarOrcamentoExcedido
from financeiro.aplicacao.manipuladores.registrar_auditoria import RegistrarAuditoria
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.orcamento import Orcamento
from financeiro.infraestrutura.registro_auditoria_memoria import RegistroAuditoriaEmMemoria
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria


def test_manipulador_alerta_pode_ser_testado_separadamente():
    repositorio = RepositorioLancamentoMemoria()
    primeiro = Lancamento("Conta 1", 70, date(2026, 8, 1), Categoria("Casa", "Despesa"))
    segundo = Lancamento("Conta 2", 40, date(2026, 8, 2), Categoria("Casa", "Despesa"))
    repositorio.adicionar(primeiro)
    repositorio.adicionar(segundo)
    manipulador = AlertarOrcamentoExcedido(
        repositorio,
        [Orcamento(Categoria("Casa", "Despesa"), 100)],
    )

    manipulador(LancamentoRegistrado(segundo.id))

    assert len(manipulador.alertas) == 1
    assert "R$ 110.00" in manipulador.alertas[0]


def test_manipulador_auditoria_pode_ser_testado_separadamente():
    repositorio = RepositorioLancamentoMemoria()
    lancamento = Lancamento("Salario", 1000, date(2026, 8, 1), Categoria("Renda", "Receita"))
    repositorio.adicionar(lancamento)
    auditoria = RegistroAuditoriaEmMemoria()
    manipulador = RegistrarAuditoria(auditoria, repositorio)

    manipulador(LancamentoRegistrado(lancamento.id))

    assert auditoria.entradas() == [
        f"LancamentoRegistrado: lancamento {lancamento.id}, Salario, "
        "R$ 1000.00, Renda (Receita)"
    ]

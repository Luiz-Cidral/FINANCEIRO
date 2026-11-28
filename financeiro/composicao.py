import sqlite3
import logging
from collections.abc import Callable

from financeiro.aplicacao.barramento_eventos import BarramentoEventos
from financeiro.aplicacao.manipuladores.alertar_orcamento_excedido import AlertarOrcamentoExcedido
from financeiro.aplicacao.manipuladores.registrar_auditoria import RegistrarAuditoria
from financeiro.aplicacao.gerar_relatorio_mensal import GerarRelatorioMensal
from financeiro.aplicacao.importar_extrato import ImportarExtrato
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.aplicacao.listar_lancamentos import ListarLancamentos
from financeiro.aplicacao.listar_alertas_orcamento import ListarAlertasOrcamento
from financeiro.aplicacao.listar_auditoria import ListarAuditoria
from financeiro.aplicacao.conciliar_lancamento import ConciliarLancamento
from financeiro.aplicacao.cancelar_lancamento import CancelarLancamento
from financeiro.aplicacao.sistema import AplicacaoFinanceira
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.orcamento import Orcamento
from financeiro.infraestrutura.exportador_relatorio import ExportadorCSV
from financeiro.infraestrutura.esquema_sqlite import criar_esquema
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.infraestrutura.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite
from financeiro.infraestrutura.barramento_em_memoria import BarramentoEmMemoria
from financeiro.infraestrutura.registro_auditoria_memoria import RegistroAuditoriaEmMemoria
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


def montar_aplicacao(
    armazenamento: str = "sqlite",
    caminho_banco: str = ":memory:",
    orcamentos: list[Orcamento] | None = None,
    registrar: Callable[[str], None] | None = None,
) -> AplicacaoFinanceira:
    # Raiz de composicao: o unico lugar que conhece as tres camadas.
    repositorio_lancamento: RepositorioLancamento
    if armazenamento == "memoria":
        repositorio_lancamento = RepositorioLancamentoMemoria()
    elif armazenamento == "sqlite":
        conexao = sqlite3.connect(caminho_banco)
        criar_esquema(conexao)
        repositorio_lancamento = RepositorioLancamentoSQLite(conexao)
    else:
        raise ValueError(f"Armazenamento desconhecido: {armazenamento}")

    exportador_relatorio = ExportadorCSV()
    auditoria = RegistroAuditoriaEmMemoria()
    def registrar_falha(evento: object, manipulador: Callable, erro: Exception) -> None:
        nome = getattr(manipulador, "__name__", type(manipulador).__name__)
        mensagem = (
            f"Falha no manipulador {nome} para {type(evento).__name__}: "
            f"{type(erro).__name__}: {erro}"
        )
        auditoria.registrar(mensagem)
        (registrar or logging.getLogger("financeiro").warning)(mensagem)

    barramento: BarramentoEventos = BarramentoEmMemoria(ao_falhar=registrar_falha)
    alertas_orcamento = AlertarOrcamentoExcedido(repositorio_lancamento, orcamentos or [])
    barramento.inscrever(LancamentoRegistrado, alertas_orcamento)
    barramento.inscrever(
        LancamentoRegistrado,
        RegistrarAuditoria(auditoria, repositorio_lancamento),
    )
    registrar_lancamento = RegistrarLancamento(repositorio_lancamento, barramento)
    return AplicacaoFinanceira(
        importar_extrato=ImportarExtrato(registrar_lancamento),
        gerar_relatorio_mensal=GerarRelatorioMensal(repositorio_lancamento, exportador_relatorio),
        registrar_lancamento=registrar_lancamento,
        listar_lancamentos=ListarLancamentos(repositorio_lancamento),
        listar_alertas_orcamento=ListarAlertasOrcamento(alertas_orcamento),
        listar_auditoria=ListarAuditoria(auditoria),
        conciliar_lancamento=ConciliarLancamento(repositorio_lancamento),
        cancelar_lancamento=CancelarLancamento(repositorio_lancamento),
        alertas_orcamento=alertas_orcamento,
        barramento=barramento,
        auditoria=auditoria,
    )

import sqlite3

from financeiro.aplicacao.gerar_relatorio_mensal import GerarRelatorioMensal
from financeiro.aplicacao.importar_extrato import ImportarExtrato
from financeiro.aplicacao.observadores.alertar_orcamento_excedido import AlertarOrcamentoExcedido
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.aplicacao.sistema import AplicacaoFinanceira
from financeiro.dominio.orcamento import Orcamento
from financeiro.infraestrutura.exportador_relatorio import ExportadorCSV
from financeiro.infraestrutura.esquema_sqlite import criar_esquema
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.infraestrutura.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


def montar_aplicacao(
    armazenamento: str = "sqlite",
    caminho_banco: str = ":memory:",
    orcamentos: list[Orcamento] | None = None,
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
    registrar_lancamento = RegistrarLancamento(repositorio_lancamento)
    alertas_orcamento = AlertarOrcamentoExcedido(repositorio_lancamento, orcamentos or [])
    registrar_lancamento.adicionar_observador(alertas_orcamento)
    return AplicacaoFinanceira(
        importar_extrato=ImportarExtrato(registrar_lancamento),
        gerar_relatorio_mensal=GerarRelatorioMensal(repositorio_lancamento, exportador_relatorio),
        registrar_lancamento=registrar_lancamento,
        alertas_orcamento=alertas_orcamento,
    )

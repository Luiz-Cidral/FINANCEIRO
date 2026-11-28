import sqlite3

from financeiro.criador_leitor import CriadorLeitor
from financeiro.criador_importador import CriadorImportador
from financeiro.exportador_relatorio import ExportadorCSV
from financeiro.esquema_sqlite import criar_esquema
from financeiro.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite
from financeiro.servico_importacao import ServicoImportacao


def montar_aplicacao(caminho_banco: str = "financeiro.db") -> ServicoImportacao:
    # Raiz de composicao: monta os colaboradores do fluxo de importacao.
    criador_leitor = CriadorLeitor()
    criador_importador = CriadorImportador()
    conexao = sqlite3.connect(caminho_banco)
    criar_esquema(conexao)
    repositorio_lancamento = RepositorioLancamentoSQLite(conexao)
    exportador_relatorio = ExportadorCSV()
    return ServicoImportacao(
        criador_leitor,
        criador_importador,
        repositorio_lancamento,
        exportador_relatorio,
    )

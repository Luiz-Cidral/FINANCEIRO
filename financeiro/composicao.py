from financeiro.criador_leitor import CriadorLeitor
from financeiro.criador_importador import CriadorImportador
from financeiro.exportador_relatorio import ExportadorCSV
from financeiro.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.servico_importacao import ServicoImportacao


def montar_aplicacao() -> ServicoImportacao:
    # Raiz de composicao: monta os colaboradores do fluxo de importacao.
    criador_leitor = CriadorLeitor()
    criador_importador = CriadorImportador()
    repositorio_lancamento = RepositorioLancamentoMemoria()
    exportador_relatorio = ExportadorCSV()
    return ServicoImportacao(
        criador_leitor,
        criador_importador,
        repositorio_lancamento,
        exportador_relatorio,
    )

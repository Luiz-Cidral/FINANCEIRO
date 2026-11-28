from financeiro.criador_importador import CriadorImportador
from financeiro.exportador_relatorio import ExportadorCSV
from financeiro.servico_importacao import ServicoImportacao


def montar_aplicacao() -> ServicoImportacao:
    # Raiz de composicao: monta os colaboradores do fluxo de importacao.
    criador_importador = CriadorImportador()
    exportador_relatorio = ExportadorCSV()
    return ServicoImportacao(criador_importador, exportador_relatorio)

from financeiro.banco_extrato import BancoExtrato
from financeiro.criador_importador import CriadorImportador
from financeiro.extrato import Extrato
from financeiro.exportador_relatorio import ExportadorRelatorio
from financeiro.fechamento import Fechamento


class ServicoImportacao:
    # Coordena a leitura do extrato e a geracao do relatorio.

    def __init__(
        self,
        criador_importador: CriadorImportador,
        exportador_relatorio: ExportadorRelatorio,
    ) -> None:
        self._criador_importador = criador_importador
        self._exportador_relatorio = exportador_relatorio

    def importar(
        self,
        caminho_extrato: str,
        banco: BancoExtrato,
        mes: int,
        ano: int,
        caminho_relatorio: str,
    ) -> Extrato:
        leitor = self._criador_importador.criar(banco)
        lancamentos = leitor.ler(caminho_extrato)
        fechamento = Fechamento(mes, ano, lancamentos)
        relatorio = Extrato(mes, ano, fechamento)
        self._exportador_relatorio.exportar(relatorio, caminho_relatorio)
        return relatorio

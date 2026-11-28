from financeiro.banco_extrato import BancoExtrato
from financeiro.criador_leitor import CriadorLeitor
from financeiro.criador_importador import CriadorImportador
from financeiro.extrato import Extrato
from financeiro.exportador_relatorio import ExportadorRelatorio
from financeiro.fechamento import Fechamento
from financeiro.formato_arquivo import FormatoArquivo


class ServicoImportacao:
    # Coordena a leitura do extrato e a geracao do relatorio.

    def __init__(
        self,
        criador_leitor: CriadorLeitor,
        criador_importador: CriadorImportador,
        exportador_relatorio: ExportadorRelatorio,
    ) -> None:
        self._criador_leitor = criador_leitor
        self._criador_importador = criador_importador
        self._exportador_relatorio = exportador_relatorio

    def importar(
        self,
        caminho_extrato: str,
        mes: int,
        ano: int,
        caminho_relatorio: str,
        banco: BancoExtrato | None = None,
        formato: FormatoArquivo | None = None,
    ) -> Extrato:
        if banco is None and formato is None:
            raise ValueError("Informe o banco ou o formato do arquivo")
        if banco is not None and formato is not None:
            raise ValueError("Informe somente o banco ou o formato do arquivo")

        if banco is not None:
            leitor = self._criador_importador.criar(banco)
        else:
            leitor = self._criador_leitor.criar(formato)

        lancamentos = leitor.ler(caminho_extrato)
        fechamento = Fechamento(mes, ano, lancamentos)
        relatorio = Extrato(mes, ano, fechamento)
        self._exportador_relatorio.exportar(relatorio, caminho_relatorio)
        return relatorio

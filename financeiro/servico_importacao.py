from datetime import date, timedelta

from financeiro.banco_extrato import BancoExtrato
from financeiro.criador_leitor import CriadorLeitor
from financeiro.criador_importador import CriadorImportador
from financeiro.extrato import Extrato
from financeiro.exportador_relatorio import ExportadorRelatorio
from financeiro.fechamento import Fechamento
from financeiro.formato_arquivo import FormatoArquivo
from financeiro.repositorio_lancamento import RepositorioLancamento


class ServicoImportacao:
    # Coordena a leitura do extrato e a geracao do relatorio.

    def __init__(
        self,
        criador_leitor: CriadorLeitor,
        criador_importador: CriadorImportador,
        repositorio_lancamento: RepositorioLancamento,
        exportador_relatorio: ExportadorRelatorio,
    ) -> None:
        self._criador_leitor = criador_leitor
        self._criador_importador = criador_importador
        self._repositorio_lancamento = repositorio_lancamento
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
        inicio, fim = self._obter_periodo(mes, ano)

        if banco is not None:
            leitor = self._criador_importador.criar(banco)
        else:
            leitor = self._criador_leitor.criar(formato)

        lancamentos = leitor.ler(caminho_extrato)
        for lancamento in lancamentos:
            self._repositorio_lancamento.adicionar(lancamento)

        lancamentos_periodo = self._repositorio_lancamento.listar_por_periodo(inicio, fim)
        fechamento = Fechamento(mes, ano, lancamentos_periodo)
        relatorio = Extrato(mes, ano, fechamento)
        self._exportador_relatorio.exportar(relatorio, caminho_relatorio)
        return relatorio

    def _obter_periodo(self, mes: int, ano: int) -> tuple[date, date]:
        if not 1 <= mes <= 12:
            raise ValueError("Mes deve estar entre 1 e 12")
        if ano < 2000:
            raise ValueError("Ano invalido")

        inicio = date(ano, mes, 1)
        if mes == 12:
            proximo_mes = date(ano + 1, 1, 1)
        else:
            proximo_mes = date(ano, mes + 1, 1)

        fim = proximo_mes - timedelta(days=1)
        return inicio, fim

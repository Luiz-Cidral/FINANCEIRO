from datetime import date, timedelta

from financeiro.aplicacao.exportador_relatorio import ExportadorRelatorio
from financeiro.dominio.extrato import Extrato
from financeiro.dominio.fechamento import Fechamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class GerarRelatorioMensal:
    """Caso de uso: montar e exportar o fechamento de um mes."""

    def __init__(
        self,
        repositorio_lancamento: RepositorioLancamento,
        exportador_relatorio: ExportadorRelatorio,
    ) -> None:
        self._repositorio_lancamento = repositorio_lancamento
        self._exportador_relatorio = exportador_relatorio

    def executar(self, mes: int, ano: int, caminho: str) -> Extrato:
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

        lancamentos = self._repositorio_lancamento.listar_por_periodo(inicio, fim)
        fechamento = Fechamento(mes, ano, lancamentos)
        relatorio = Extrato(mes, ano, fechamento)
        self._exportador_relatorio.exportar(relatorio, caminho)
        return relatorio

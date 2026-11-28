from datetime import date, timedelta

from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.orcamento import Orcamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class AlertarOrcamentoExcedido:
    """Registra um alerta quando uma despesa ultrapassa o orcamento mensal."""

    def __init__(
        self,
        repositorio_lancamento: RepositorioLancamento,
        orcamentos: list[Orcamento],
    ) -> None:
        self._repositorio_lancamento = repositorio_lancamento
        self._orcamentos = list(orcamentos)
        self._alertas: list[str] = []

    @property
    def alertas(self) -> list[str]:
        return list(self._alertas)

    def __call__(self, evento: LancamentoRegistrado) -> None:
        lancamento = self._repositorio_lancamento.obter(evento.lancamento_id)
        if lancamento.categoria.tipo != "Despesa":
            return

        inicio = date(lancamento.data.year, lancamento.data.month, 1)
        if lancamento.data.month == 12:
            proximo_mes = date(lancamento.data.year + 1, 1, 1)
        else:
            proximo_mes = date(lancamento.data.year, lancamento.data.month + 1, 1)
        fim = proximo_mes - timedelta(days=1)

        lancamentos_mes = self._repositorio_lancamento.listar_por_periodo(inicio, fim)
        for orcamento in self._orcamentos:
            if not orcamento.categoria.contem(lancamento.categoria):
                continue

            total_gasto = sum(
                item.valor
                for item in lancamentos_mes
                if item.categoria.tipo == "Despesa"
                and item.situacao != "Cancelado"
                and orcamento.categoria.contem(item.categoria)
            )
            gasto_anterior = total_gasto - lancamento.valor
            if not orcamento.excedeu_limite(gasto_anterior) and orcamento.excedeu_limite(total_gasto):
                self._alertas.append(
                    f"Orcamento de {orcamento.categoria.nome} excedido: "
                    f"gasto de R$ {total_gasto:.2f} para limite de R$ {orcamento.limite_maximo:.2f}"
                )

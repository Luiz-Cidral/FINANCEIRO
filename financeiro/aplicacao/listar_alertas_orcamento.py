from financeiro.aplicacao.manipuladores.alertar_orcamento_excedido import AlertarOrcamentoExcedido


class ListarAlertasOrcamento:
    """Caso de uso: consultar alertas de orcamento gerados."""

    def __init__(self, alertar_orcamento: AlertarOrcamentoExcedido) -> None:
        self._alertar_orcamento = alertar_orcamento

    def executar(self) -> list[str]:
        return self._alertar_orcamento.alertas

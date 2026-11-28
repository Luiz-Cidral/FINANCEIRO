from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class ConciliarLancamento:
    """Caso de uso: confirmar que um lancamento bate com o extrato."""

    def __init__(self, repositorio_lancamento: RepositorioLancamento) -> None:
        self._repositorio_lancamento = repositorio_lancamento

    def executar(self, lancamento_id: int) -> Lancamento:
        lancamento = self._repositorio_lancamento.obter(lancamento_id)
        lancamento.conciliar()
        self._repositorio_lancamento.atualizar(lancamento)
        return lancamento

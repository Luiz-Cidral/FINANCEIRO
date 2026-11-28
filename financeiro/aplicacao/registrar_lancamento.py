from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class RegistrarLancamento:
    """Caso de uso: guardar um lancamento financeiro."""

    def __init__(self, repositorio_lancamento: RepositorioLancamento) -> None:
        self._repositorio_lancamento = repositorio_lancamento

    def executar(self, lancamento: Lancamento) -> Lancamento:
        self._repositorio_lancamento.adicionar(lancamento)
        return lancamento

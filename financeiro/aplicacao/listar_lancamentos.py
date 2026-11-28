from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class ListarLancamentos:
    """Caso de uso: consultar todos os lancamentos registrados."""

    def __init__(self, repositorio_lancamento: RepositorioLancamento) -> None:
        self._repositorio_lancamento = repositorio_lancamento

    def executar(self) -> list[Lancamento]:
        return self._repositorio_lancamento.listar()

from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento
from financeiro.aplicacao.observador_de_lancamento import ObservadorDeLancamento


class RegistrarLancamento:
    """Caso de uso: guardar um lancamento financeiro."""

    def __init__(self, repositorio_lancamento: RepositorioLancamento) -> None:
        self._repositorio_lancamento = repositorio_lancamento
        self._observadores: list[ObservadorDeLancamento] = []

    def adicionar_observador(self, observador: ObservadorDeLancamento) -> None:
        self._observadores.append(observador)

    def remover_observador(self, observador: ObservadorDeLancamento) -> None:
        self._observadores.remove(observador)

    def executar(self, lancamento: Lancamento) -> Lancamento:
        self._repositorio_lancamento.adicionar(lancamento)
        for observador in self._observadores:
            observador.atualizar(lancamento)
        return lancamento

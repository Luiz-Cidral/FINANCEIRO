from abc import ABC, abstractmethod
from datetime import date

from financeiro.dominio.lancamento import Lancamento


class LancamentoNaoEncontradoError(Exception):
    pass


class RepositorioLancamento(ABC):
    # Define as consultas e operacoes usadas para guardar lancamentos.

    @abstractmethod
    def adicionar(self, lancamento: Lancamento) -> None:
        pass

    @abstractmethod
    def atualizar(self, lancamento: Lancamento) -> None:
        pass

    @abstractmethod
    def obter(self, id: int) -> Lancamento:
        pass

    @abstractmethod
    def listar(self) -> list[Lancamento]:
        pass

    @abstractmethod
    def listar_por_periodo(self, inicio: date, fim: date) -> list[Lancamento]:
        pass

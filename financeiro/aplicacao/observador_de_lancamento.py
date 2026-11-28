from abc import ABC, abstractmethod

from financeiro.dominio.lancamento import Lancamento


class ObservadorDeLancamento(ABC):
    """Contrato para quem reage ao registro de um lancamento."""

    @abstractmethod
    def atualizar(self, lancamento: Lancamento) -> None:
        pass

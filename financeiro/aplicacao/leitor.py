from abc import ABC, abstractmethod

from financeiro.dominio.lancamento import Lancamento


class Leitor(ABC):
    # Contrato para os objetos que leem extratos.

    @abstractmethod
    def ler(self, caminho: str) -> list[Lancamento]:
        pass

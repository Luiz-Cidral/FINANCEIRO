from abc import ABC, abstractmethod
from collections.abc import Callable
from typing import Any


Manipulador = Callable[[Any], None]


class BarramentoEventos(ABC):
    """Porta usada para publicar fatos e inscrever manipuladores."""

    @abstractmethod
    def inscrever(self, tipo_evento: type, manipulador: Manipulador) -> None:
        pass

    @abstractmethod
    def publicar(self, evento: object) -> None:
        pass

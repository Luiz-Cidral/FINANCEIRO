from abc import ABC, abstractmethod


class RegistroAuditoria(ABC):
    """Porta para registrar e consultar as entradas de auditoria."""

    @abstractmethod
    def registrar(self, entrada: str) -> None:
        pass

    @abstractmethod
    def entradas(self) -> list[str]:
        pass

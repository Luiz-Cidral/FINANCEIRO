from financeiro.aplicacao.registro_auditoria import RegistroAuditoria


class RegistroAuditoriaEmMemoria(RegistroAuditoria):
    """Mantem as entradas de auditoria durante a execucao do programa."""

    def __init__(self) -> None:
        self._entradas: list[str] = []

    def registrar(self, entrada: str) -> None:
        self._entradas.append(entrada)

    def entradas(self) -> list[str]:
        return list(self._entradas)

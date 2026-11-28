from financeiro.aplicacao.registro_auditoria import RegistroAuditoria


class ListarAuditoria:
    """Caso de uso: consultar os registros de auditoria disponiveis."""

    def __init__(self, registro_auditoria: RegistroAuditoria) -> None:
        self._registro_auditoria = registro_auditoria

    def executar(self) -> list[str]:
        return self._registro_auditoria.entradas()

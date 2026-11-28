from abc import ABC, abstractmethod

from financeiro.dominio.extrato import Extrato


class ExportadorRelatorio(ABC):
    # Define como um relatorio pode ser exportado para fora do sistema.

    def exportar(self, relatorio: Extrato, caminho: str) -> None:
        resumo = relatorio.gerar_resumo()
        cabecalho = f"Relatorio financeiro - {resumo['periodo']}"
        corpo = [
            ("Total de lancamentos", str(resumo["total_lancamentos"])),
            ("Total de creditos", f"R$ {resumo['total_creditos']:.2f}"),
            ("Total de debitos", f"R$ {resumo['total_debitos']:.2f}"),
            ("Saldo final", f"R$ {resumo['saldo_final']:.2f}"),
        ]
        rodape = "Fim do relatorio"
        documento = self._criar_documento(cabecalho, corpo, rodape)
        self._salvar(documento, caminho)

    @abstractmethod
    def _criar_documento(
        self,
        cabecalho: str,
        corpo: list[tuple[str, str]],
        rodape: str,
    ) -> str | bytes:
        pass

    def _salvar(self, documento: str | bytes, caminho: str) -> None:
        if isinstance(documento, bytes):
            with open(caminho, "wb") as arquivo:
                arquivo.write(documento)
        else:
            with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
                arquivo.write(documento)

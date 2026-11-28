import csv
import html
from abc import ABC, abstractmethod
from io import StringIO

from financeiro.extrato import Extrato


class ExportadorRelatorio(ABC):
    # Mantem o fluxo comum e deixa o formato do documento para as subclasses.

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
    def _criar_documento(self, cabecalho: str, corpo: list[tuple[str, str]], rodape: str) -> str | bytes:
        pass

    def _salvar(self, documento: str | bytes, caminho: str) -> None:
        if isinstance(documento, bytes):
            with open(caminho, "wb") as arquivo:
                arquivo.write(documento)
        else:
            with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
                arquivo.write(documento)


class ExportadorCSV(ExportadorRelatorio):
    # Organiza cada informacao do relatorio em uma linha CSV.

    def _criar_documento(self, cabecalho: str, corpo: list[tuple[str, str]], rodape: str) -> str:
        arquivo = StringIO(newline="")
        escritor = csv.writer(arquivo)
        escritor.writerow([cabecalho])
        escritor.writerow(["Informacao", "Valor"])
        escritor.writerows(corpo)
        escritor.writerow([rodape])
        return arquivo.getvalue()


class ExportadorHTML(ExportadorRelatorio):
    # Monta o relatorio como uma pagina HTML simples.

    def _criar_documento(self, cabecalho: str, corpo: list[tuple[str, str]], rodape: str) -> str:
        linhas = "\n".join(
            f"<tr><th>{html.escape(nome)}</th><td>{html.escape(valor)}</td></tr>"
            for nome, valor in corpo
        )
        return (
            "<!DOCTYPE html>\n<html lang=\"pt-BR\">\n<head>\n"
            "<meta charset=\"utf-8\">\n<title>Relatorio financeiro</title>\n"
            f"</head>\n<body>\n<h1>{html.escape(cabecalho)}</h1>\n"
            f"<table>\n{linhas}\n</table>\n<footer>{html.escape(rodape)}</footer>\n"
            "</body>\n</html>\n"
        )


class ExportadorPDF(ExportadorRelatorio):
    # Cria um PDF simples de uma pagina usando apenas recursos do Python.

    def _criar_documento(self, cabecalho: str, corpo: list[tuple[str, str]], rodape: str) -> bytes:
        linhas = [cabecalho]
        linhas.extend(f"{nome}: {valor}" for nome, valor in corpo)
        linhas.append(rodape)

        comandos = ["BT", "/F1 12 Tf", "50 780 Td", "16 TL"]
        for indice, linha in enumerate(linhas):
            if indice > 0:
                comandos.append("T*")
            texto = self._escapar_texto(linha)
            comandos.append(f"({texto}) Tj")
        comandos.append("ET")
        fluxo = "\n".join(comandos).encode("cp1252", errors="replace")

        objetos = [
            b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 842] "
            b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
            b"<< /Length " + str(len(fluxo)).encode("ascii") + b" >>\nstream\n" + fluxo + b"\nendstream",
        ]

        documento = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        deslocamentos = [0]
        for indice, objeto in enumerate(objetos, start=1):
            deslocamentos.append(len(documento))
            documento.extend(f"{indice} 0 obj\n".encode("ascii"))
            documento.extend(objeto)
            documento.extend(b"\nendobj\n")

        inicio_referencia = len(documento)
        documento.extend(f"xref\n0 {len(objetos) + 1}\n".encode("ascii"))
        documento.extend(b"0000000000 65535 f \n")
        for deslocamento in deslocamentos[1:]:
            documento.extend(f"{deslocamento:010d} 00000 n \n".encode("ascii"))
        documento.extend(
            f"trailer\n<< /Size {len(objetos) + 1} /Root 1 0 R >>\n"
            f"startxref\n{inicio_referencia}\n%%EOF\n".encode("ascii")
        )
        return bytes(documento)

    def _escapar_texto(self, texto: str) -> str:
        return texto.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

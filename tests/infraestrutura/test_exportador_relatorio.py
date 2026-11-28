import csv
from datetime import date
from io import StringIO

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.extrato import Extrato
from financeiro.infraestrutura.exportador_relatorio import ExportadorCSV, ExportadorHTML, ExportadorPDF
from financeiro.dominio.fechamento import Fechamento
from financeiro.dominio.lancamento import Lancamento


class TestExportadorRelatorio:

    def setup_method(self) -> None:
        categoria_receita = Categoria("Salario", "Receita")
        categoria_despesa = Categoria("Moradia", "Despesa")
        lancamentos = [
            Lancamento("Salario", 3000.0, date(2026, 8, 1), categoria_receita),
            Lancamento("Aluguel", 1200.0, date(2026, 8, 5), categoria_despesa),
        ]
        fechamento = Fechamento(8, 2026, lancamentos)
        self.relatorio = Extrato(8, 2026, fechamento)

    def test_exportador_csv_salva_relatorio(self, tmp_path) -> None:
        caminho = tmp_path / "relatorio.csv"

        ExportadorCSV().exportar(self.relatorio, str(caminho))

        linhas = list(csv.reader(StringIO(caminho.read_text(encoding="utf-8"))))
        assert linhas[0] == ["Relatorio financeiro - 08/2026"]
        assert ["Saldo final", "R$ 1800.00"] in linhas
        assert linhas[-1] == ["Fim do relatorio"]

    def test_exportador_html_salva_relatorio(self, tmp_path) -> None:
        caminho = tmp_path / "relatorio.html"

        ExportadorHTML().exportar(self.relatorio, str(caminho))

        conteudo = caminho.read_text(encoding="utf-8")
        assert "<!DOCTYPE html>" in conteudo
        assert "Relatorio financeiro - 08/2026" in conteudo
        assert "R$ 1800.00" in conteudo
        assert "Fim do relatorio" in conteudo

    def test_exportador_pdf_salva_arquivo_pdf(self, tmp_path) -> None:
        caminho = tmp_path / "relatorio.pdf"

        ExportadorPDF().exportar(self.relatorio, str(caminho))

        conteudo = caminho.read_bytes()
        assert conteudo.startswith(b"%PDF-1.4")
        assert b"Relatorio financeiro - 08/2026" in conteudo
        assert b"R$ 1800.00" in conteudo
        assert conteudo.endswith(b"%%EOF\n")

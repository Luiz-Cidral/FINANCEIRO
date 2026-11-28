import pytest

from financeiro.infraestrutura.criador_leitor import CriadorLeitor
from financeiro.infraestrutura.formato_arquivo import FormatoArquivo
from financeiro.infraestrutura.leitor import LeitorCSV, LeitorJSON


class TestCriadorLeitor:

    def setup_method(self) -> None:
        self.criador = CriadorLeitor()

    def test_cria_leitor_csv(self) -> None:
        assert isinstance(self.criador.criar(FormatoArquivo.CSV), LeitorCSV)

    def test_cria_leitor_json(self) -> None:
        assert isinstance(self.criador.criar(FormatoArquivo.JSON), LeitorJSON)

    def test_formato_desconhecido_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Formato de arquivo desconhecido"):
            self.criador.criar("xml")

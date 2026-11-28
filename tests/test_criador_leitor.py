import pytest

from financeiro.criador_leitor import CriadorLeitor
from financeiro.formato_arquivo import FormatoArquivo
from financeiro.leitor import LeitorCSV, LeitorJSON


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

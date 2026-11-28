import pytest

from financeiro.infraestrutura.banco_extrato import BancoExtrato
from financeiro.infraestrutura.criador_importador import CriadorImportador
from financeiro.infraestrutura.leitor import ImportadorBancoX, ImportadorBancoY


class TestCriadorImportador:

    def setup_method(self) -> None:
        self.criador = CriadorImportador()

    def test_cria_importador_banco_x(self) -> None:
        importador = self.criador.criar(BancoExtrato.BANCO_X)

        assert isinstance(importador, ImportadorBancoX)

    def test_cria_importador_banco_y(self) -> None:
        importador = self.criador.criar(BancoExtrato.BANCO_Y)

        assert isinstance(importador, ImportadorBancoY)

    def test_banco_desconhecido_lanca_excecao(self) -> None:
        with pytest.raises(ValueError, match="Banco de extrato desconhecido"):
            self.criador.criar("banco_z")

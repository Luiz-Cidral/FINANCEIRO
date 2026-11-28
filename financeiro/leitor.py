import csv
import json
from abc import ABC, abstractmethod
from datetime import date

from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento


class Leitor(ABC):
    # Define o contrato para leitores de arquivos de extrato.

    @abstractmethod
    def ler(self, caminho: str) -> list[Lancamento]:
        pass


def _criar_lancamentos(registros: list[dict]) -> list[Lancamento]:
    lancamentos = []
    for registro in registros:
        categoria = Categoria(registro["categoria"], registro["tipo"])
        lancamento = Lancamento(
            descricao=registro["descricao"],
            valor=float(registro["valor"]),
            data_lancamento=date.fromisoformat(registro["data"]),
            categoria=categoria,
        )
        lancamentos.append(lancamento)

    return lancamentos


class LeitorCSV(Leitor):
    # Le extratos CSV com cabecalho e colunas padronizadas.

    def ler(self, caminho: str) -> list[Lancamento]:
        with open(caminho, newline="", encoding="utf-8") as arquivo:
            registros = list(csv.DictReader(arquivo))

        return _criar_lancamentos(registros)


class LeitorJSON(Leitor):
    # Le extratos JSON em que os lancamentos estao em uma lista de registros.

    def ler(self, caminho: str) -> list[Lancamento]:
        with open(caminho, encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

        if not isinstance(registros, list):
            raise ValueError("O arquivo JSON deve conter uma lista de lancamentos")

        for registro in registros:
            if not isinstance(registro, dict):
                raise ValueError("Cada lancamento do arquivo JSON deve ser um objeto")

        return _criar_lancamentos(registros)


class ImportadorBancoX(Leitor):
    # Le CSV do Banco X, que usa os campos padronizados do projeto.

    def ler(self, caminho: str) -> list[Lancamento]:
        with open(caminho, newline="", encoding="utf-8") as arquivo:
            registros = list(csv.DictReader(arquivo))

        return _criar_lancamentos(registros)


class ImportadorBancoY(Leitor):
    # Converte os nomes de campos do CSV do Banco Y para o formato do projeto.

    def ler(self, caminho: str) -> list[Lancamento]:
        with open(caminho, newline="", encoding="utf-8") as arquivo:
            registros_banco = list(csv.DictReader(arquivo))

        registros = []
        for registro in registros_banco:
            registros.append(
                {
                    "descricao": registro["historico"],
                    "valor": registro["quantia"],
                    "data": registro["data_movimento"],
                    "categoria": registro["categoria"],
                    "tipo": registro["tipo"],
                }
            )

        return _criar_lancamentos(registros)

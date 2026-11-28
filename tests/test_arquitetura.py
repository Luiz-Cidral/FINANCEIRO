import ast
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1] / "financeiro"


def _camadas_importadas(camada: str) -> set[str]:
    importadas = set()
    for arquivo in (RAIZ / camada).rglob("*.py"):
        arvore = ast.parse(arquivo.read_text(encoding="utf-8"))
        for no in ast.walk(arvore):
            if isinstance(no, ast.ImportFrom) and no.module:
                partes = no.module.split(".")
                if len(partes) > 1 and partes[0] == "financeiro":
                    importadas.add(partes[1])
    return importadas


def test_dominio_nao_importa_aplicacao_ou_infraestrutura() -> None:
    assert not _camadas_importadas("dominio") & {"aplicacao", "infraestrutura"}


def test_aplicacao_nao_importa_infraestrutura() -> None:
    assert "infraestrutura" not in _camadas_importadas("aplicacao")

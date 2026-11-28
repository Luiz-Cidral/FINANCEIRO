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


def test_infraestrutura_importa_apenas_aplicacao_e_dominio() -> None:
    dependencias = _camadas_importadas("infraestrutura") - {"infraestrutura"}
    assert dependencias <= {"aplicacao", "dominio"}


def test_entrada_nao_importa_infraestrutura() -> None:
    assert "infraestrutura" not in _camadas_importadas("entrada")


def test_entrada_importa_apenas_aplicacao_e_dominio() -> None:
    assert _camadas_importadas("entrada") <= {"aplicacao", "dominio"}


def test_camadas_internas_nao_importam_entrada() -> None:
    for camada in ["dominio", "aplicacao", "infraestrutura"]:
        assert "entrada" not in _camadas_importadas(camada)


def test_dominio_nao_importa_sqlite3() -> None:
    for arquivo in (RAIZ / "dominio").rglob("*.py"):
        arvore = ast.parse(arquivo.read_text(encoding="utf-8"))
        for no in ast.walk(arvore):
            if isinstance(no, ast.Import):
                assert all(alias.name != "sqlite3" for alias in no.names)
            if isinstance(no, ast.ImportFrom):
                assert no.module != "sqlite3"


def test_apenas_a_raiz_de_composicao_fica_fora_das_camadas() -> None:
    arquivos_soltos = {
        arquivo.name
        for arquivo in RAIZ.glob("*.py")
        if arquivo.name != "__init__.py"
    }
    assert arquivos_soltos == {"composicao.py"}

import subprocess
import sys
from pathlib import Path

from main import main


def test_main_executa_cenario_com_armazenamento_em_memoria():
    saidas: list[str] = []

    main(["cenario", "--armazenamento", "memoria"], saida=saidas.append)

    assert any("Cenario financeiro" in texto for texto in saidas)
    assert any("orcamento" in texto.lower() and "excedido" in texto.lower() for texto in saidas)


def test_main_abre_menu_com_entrada_simulada():
    saidas: list[str] = []

    main(["menu", "--armazenamento", "memoria"], entrada=lambda pergunta: "0", saida=saidas.append)

    assert "Sistema encerrado." in saidas


def test_main_sqlite_mantem_lancamento_apos_reiniciar(tmp_path):
    raiz = Path(__file__).resolve().parents[1]
    caminho_banco = tmp_path / "financeiro.db"
    argumentos = [
        sys.executable,
        str(raiz / "main.py"),
        "menu",
        "--armazenamento",
        "sqlite",
        "--banco",
        str(caminho_banco),
    ]
    respostas_primeira_execucao = "1\nSalario\n1500\n2026-10-01\nRenda\nReceita\n6\n1\n0\n"
    primeira_execucao = subprocess.run(
        argumentos,
        input=respostas_primeira_execucao,
        text=True,
        capture_output=True,
        cwd=raiz,
        check=True,
    )
    segunda_execucao = subprocess.run(
        argumentos,
        input="2\n0\n",
        text=True,
        capture_output=True,
        cwd=raiz,
        check=True,
    )

    assert "Lancamento 1 registrado com sucesso." in primeira_execucao.stdout
    assert "Salario" in segunda_execucao.stdout
    assert "R$ 1500.00" in segunda_execucao.stdout
    assert "Conciliado" in segunda_execucao.stdout

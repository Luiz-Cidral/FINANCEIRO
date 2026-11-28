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

import json
from datetime import date

import pytest

from financeiro.infraestrutura.leitor import ImportadorBancoX, ImportadorBancoY, Leitor, LeitorCSV, LeitorJSON


class TestLeitor:

    def test_leitor_e_abstrato(self) -> None:
        with pytest.raises(TypeError):
            Leitor()

    def test_leitor_csv_cria_lancamentos(self, tmp_path) -> None:
        caminho = tmp_path / "extrato.csv"
        caminho.write_text(
            "descricao,valor,data,categoria,tipo\n"
            "Salario,2500.0,2026-06-01,Renda,Receita\n"
            "Aluguel,900.0,2026-06-05,Moradia,Despesa\n",
            encoding="utf-8",
        )

        lancamentos = LeitorCSV().ler(str(caminho))

        assert len(lancamentos) == 2
        assert lancamentos[0].descricao == "Salario"
        assert lancamentos[0].valor == 2500.0
        assert lancamentos[0].data == date(2026, 6, 1)
        assert lancamentos[0].categoria.nome == "Renda"
        assert lancamentos[0].categoria.tipo == "Receita"
        assert lancamentos[1].obter_valor_liquido() == -900.0

    def test_leitor_json_cria_lancamentos(self, tmp_path) -> None:
        caminho = tmp_path / "extrato.json"
        registros = [
            {
                "descricao": "Mercado",
                "valor": 125.5,
                "data": "2026-06-10",
                "categoria": "Alimentacao",
                "tipo": "Despesa",
            }
        ]
        caminho.write_text(json.dumps(registros), encoding="utf-8")

        lancamentos = LeitorJSON().ler(str(caminho))

        assert len(lancamentos) == 1
        assert lancamentos[0].descricao == "Mercado"
        assert lancamentos[0].valor == 125.5
        assert lancamentos[0].data == date(2026, 6, 10)
        assert lancamentos[0].obter_valor_liquido() == -125.5

    def test_json_com_conteudo_que_nao_e_lista_lanca_excecao(self, tmp_path) -> None:
        caminho = tmp_path / "extrato.json"
        caminho.write_text('{"descricao": "Salario"}', encoding="utf-8")

        with pytest.raises(ValueError, match="deve conter uma lista"):
            LeitorJSON().ler(str(caminho))

    def test_csv_com_data_invalida_lanca_excecao(self, tmp_path) -> None:
        caminho = tmp_path / "extrato.csv"
        caminho.write_text(
            "descricao,valor,data,categoria,tipo\nSalario,2500,01-06-2026,Renda,Receita\n",
            encoding="utf-8",
        )

        with pytest.raises(ValueError):
            LeitorCSV().ler(str(caminho))

    def test_importador_banco_x_le_seu_csv(self, tmp_path) -> None:
        caminho = tmp_path / "banco_x.csv"
        caminho.write_text(
            "descricao,valor,data,categoria,tipo\nSalario,2500,2026-06-01,Renda,Receita\n",
            encoding="utf-8",
        )

        lancamentos = ImportadorBancoX().ler(str(caminho))

        assert lancamentos[0].descricao == "Salario"
        assert lancamentos[0].valor == 2500.0

    def test_importador_banco_y_converte_seus_campos(self, tmp_path) -> None:
        caminho = tmp_path / "banco_y.csv"
        caminho.write_text(
            "historico,quantia,data_movimento,categoria,tipo\n"
            "Conta de luz,180.5,2026-06-12,Moradia,Despesa\n",
            encoding="utf-8",
        )

        lancamentos = ImportadorBancoY().ler(str(caminho))

        assert lancamentos[0].descricao == "Conta de luz"
        assert lancamentos[0].valor == 180.5
        assert lancamentos[0].data == date(2026, 6, 12)
        assert lancamentos[0].categoria.nome == "Moradia"
        assert lancamentos[0].obter_valor_liquido() == -180.5

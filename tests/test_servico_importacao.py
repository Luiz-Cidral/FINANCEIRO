from datetime import date

import pytest

from financeiro.banco_extrato import BancoExtrato
from financeiro.categoria import Categoria
from financeiro.composicao import montar_aplicacao
from financeiro.criador_leitor import CriadorLeitor
from financeiro.criador_importador import CriadorImportador
from financeiro.exportador_relatorio import ExportadorCSV, ExportadorRelatorio
from financeiro.formato_arquivo import FormatoArquivo
from financeiro.lancamento import Lancamento
from financeiro.leitor import Leitor
from financeiro.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.servico_importacao import ServicoImportacao


class LeitorFalso(Leitor):

    def __init__(self, lancamentos: list[Lancamento]) -> None:
        self._lancamentos = lancamentos

    def ler(self, caminho: str) -> list[Lancamento]:
        return self._lancamentos


class CriadorImportadorFalso(CriadorImportador):

    def __init__(self, leitor: Leitor) -> None:
        self._leitor = leitor
        self.banco_solicitado = None

    def criar(self, banco: BancoExtrato) -> Leitor:
        self.banco_solicitado = banco
        return self._leitor


class ExportadorFalso(ExportadorRelatorio):

    def _criar_documento(self, cabecalho: str, corpo: list[tuple[str, str]], rodape: str) -> str:
        return f"{cabecalho}\n{rodape}"


class TestServicoImportacao:

    def test_importa_lancamentos_e_gera_relatorio(self, tmp_path) -> None:
        caminho_extrato = tmp_path / "banco_x.csv"
        caminho_extrato.write_text(
            "descricao,valor,data,categoria,tipo\nSalario,3000,2026-08-01,Renda,Receita\n"
            "Aluguel,1200,2026-08-05,Moradia,Despesa\n"
            "Bonus,500,2026-07-31,Renda,Receita\n",
            encoding="utf-8",
        )
        caminho_relatorio = tmp_path / "relatorio.csv"
        repositorio = RepositorioLancamentoMemoria()
        servico = ServicoImportacao(
            CriadorLeitor(),
            CriadorImportador(),
            repositorio,
            ExportadorCSV(),
        )

        relatorio = servico.importar(
            str(caminho_extrato),
            8,
            2026,
            str(caminho_relatorio),
            banco=BancoExtrato.BANCO_X,
        )

        resumo = relatorio.gerar_resumo()
        assert resumo["total_lancamentos"] == 2
        assert resumo["total_creditos"] == 3000.0
        assert resumo["total_debitos"] == 1200.0
        assert resumo["saldo_final"] == 1800.0
        assert len(repositorio.listar()) == 3
        assert len(repositorio.listar_por_periodo(date(2026, 8, 1), date(2026, 8, 31))) == 2
        assert "Saldo final,R$ 1800.00" in caminho_relatorio.read_text(encoding="utf-8")

    def test_colaboradores_podem_ser_substituidos_por_dublês(self, tmp_path) -> None:
        categoria = Categoria("Renda", "Receita")
        lancamento = Lancamento("Salario", 1000.0, date(2026, 8, 1), categoria)
        leitor = LeitorFalso([lancamento])
        criador_falso = CriadorImportadorFalso(leitor)
        exportador_falso = ExportadorFalso()
        servico = ServicoImportacao(
            CriadorLeitor(),
            criador_falso,
            RepositorioLancamentoMemoria(),
            exportador_falso,
        )
        caminho_relatorio = tmp_path / "relatorio.txt"

        relatorio = servico.importar(
            "arquivo-falso.csv",
            8,
            2026,
            str(caminho_relatorio),
            banco=BancoExtrato.BANCO_Y,
        )

        assert criador_falso.banco_solicitado == BancoExtrato.BANCO_Y
        assert relatorio.gerar_resumo()["saldo_final"] == 1000.0
        assert caminho_relatorio.read_text(encoding="utf-8") == (
            "Relatorio financeiro - 08/2026\nFim do relatorio"
        )

    def test_importa_arquivo_generico_pelo_formato(self, tmp_path) -> None:
        caminho_extrato = tmp_path / "extrato.json"
        caminho_extrato.write_text(
            '[{"descricao": "Salario", "valor": 1500, "data": "2026-08-01", '
            '"categoria": "Renda", "tipo": "Receita"}]',
            encoding="utf-8",
        )
        caminho_relatorio = tmp_path / "relatorio.csv"
        servico = montar_aplicacao(str(tmp_path / "financeiro.db"))

        relatorio = servico.importar(
            str(caminho_extrato),
            8,
            2026,
            str(caminho_relatorio),
            formato=FormatoArquivo.JSON,
        )

        assert relatorio.gerar_resumo()["saldo_final"] == 1500.0
        assert caminho_relatorio.exists()

    def test_exige_informar_banco_ou_formato(self, tmp_path) -> None:
        servico = montar_aplicacao(str(tmp_path / "financeiro.db"))

        with pytest.raises(ValueError, match="Informe o banco ou o formato"):
            servico.importar("entrada", 8, 2026, str(tmp_path / "saida.csv"))

        with pytest.raises(ValueError, match="Informe somente o banco ou o formato"):
            servico.importar(
                "entrada",
                8,
                2026,
                str(tmp_path / "saida.csv"),
                banco=BancoExtrato.BANCO_X,
                formato=FormatoArquivo.CSV,
            )

from datetime import date

import pytest

from financeiro.aplicacao.exportador_relatorio import ExportadorRelatorio
from financeiro.aplicacao.gerar_relatorio_mensal import GerarRelatorioMensal
from financeiro.aplicacao.importar_extrato import ImportarExtrato
from financeiro.aplicacao.leitor import Leitor
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.orcamento import Orcamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento
from financeiro.infraestrutura.exportador_relatorio import ExportadorCSV
from financeiro.infraestrutura.leitor import LeitorJSON
from financeiro.infraestrutura.barramento_em_memoria import BarramentoEmMemoria
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria


class LeitorFalso(Leitor):

    def __init__(self, lancamentos: list[Lancamento]) -> None:
        self._lancamentos = lancamentos

    def ler(self, caminho: str) -> list[Lancamento]:
        return self._lancamentos


class ExportadorFalso(ExportadorRelatorio):

    def _criar_documento(self, cabecalho: str, corpo: list[tuple[str, str]], rodape: str) -> str:
        return f"{cabecalho}\n{rodape}"


def criar_lancamento() -> Lancamento:
    return Lancamento("Salario", 1000.0, date(2026, 8, 1), Categoria("Renda", "Receita"))


class TestCasosDeUso:

    def test_montagem_com_armazenamento_desconhecido_lanca_excecao(self) -> None:
        from financeiro.composicao import montar_aplicacao

        with pytest.raises(ValueError, match="Armazenamento desconhecido: nuvem"):
            montar_aplicacao("nuvem")

    def test_importar_extrato_le_e_guarda_lancamentos(self) -> None:
        repositorio: RepositorioLancamento = RepositorioLancamentoMemoria()
        lancamentos = [criar_lancamento()]
        caso_de_uso = ImportarExtrato(RegistrarLancamento(repositorio, BarramentoEmMemoria()))

        resultado = caso_de_uso.executar("extrato.csv", LeitorFalso(lancamentos))

        assert resultado == lancamentos
        assert repositorio.listar()[0].id == 1

    def test_registrar_lancamento_guarda_e_retorna_o_lancamento(self) -> None:
        repositorio: RepositorioLancamento = RepositorioLancamentoMemoria()
        lancamento = criar_lancamento()

        resultado = RegistrarLancamento(repositorio, BarramentoEmMemoria()).executar(lancamento)

        assert resultado is lancamento
        assert repositorio.obter(lancamento.id).descricao == "Salario"

    def test_gerar_relatorio_mensal_filtra_e_exporta(self, tmp_path) -> None:
        repositorio = RepositorioLancamentoMemoria()
        repositorio.adicionar(criar_lancamento())
        caminho = tmp_path / "relatorio.csv"

        relatorio = GerarRelatorioMensal(repositorio, ExportadorCSV()).executar(8, 2026, str(caminho))

        assert relatorio.gerar_resumo()["saldo_final"] == 1000.0
        assert "Saldo final,R$ 1000.00" in caminho.read_text(encoding="utf-8")

    def test_mes_invalido_na_geracao_do_relatorio_lanca_excecao(self, tmp_path) -> None:
        caso_de_uso = GerarRelatorioMensal(RepositorioLancamentoMemoria(), ExportadorFalso())

        with pytest.raises(ValueError, match="Mes deve estar entre 1 e 12"):
            caso_de_uso.executar(13, 2026, str(tmp_path / "relatorio.txt"))

    @pytest.mark.parametrize("armazenamento", ["memoria", "sqlite"])
    def test_mesmo_fluxo_funciona_com_memoria_e_sqlite(self, armazenamento, tmp_path) -> None:
        from financeiro.composicao import montar_aplicacao

        caminho_extrato = tmp_path / "extrato.json"
        caminho_extrato.write_text(
            '[{"descricao": "Salario", "valor": 1500, "data": "2026-08-01", '
            '"categoria": "Renda", "tipo": "Receita"}, '
            '{"descricao": "Aluguel", "valor": 1200, "data": "2026-08-05", '
            '"categoria": "Moradia", "tipo": "Despesa"}]',
            encoding="utf-8",
        )
        aplicacao = montar_aplicacao(
            armazenamento,
            str(tmp_path / f"{armazenamento}.db"),
            [Orcamento(Categoria("Moradia", "Despesa"), 100.0)],
        )
        eventos_recebidos: list[LancamentoRegistrado] = []
        aplicacao.barramento.inscrever(LancamentoRegistrado, eventos_recebidos.append)
        aplicacao.importar_extrato.executar(str(caminho_extrato), LeitorJSON())

        relatorio = aplicacao.gerar_relatorio_mensal.executar(
            8, 2026, str(tmp_path / "relatorio.csv")
        )

        assert relatorio.gerar_resumo()["saldo_final"] == 300.0
        assert len(aplicacao.alertas_orcamento.alertas) == 1
        assert len(eventos_recebidos) == 2
        assert len(aplicacao.auditoria.entradas()) == 2

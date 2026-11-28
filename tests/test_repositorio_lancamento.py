from datetime import date

import pytest

from financeiro.categoria import Categoria
from financeiro.lancamento import Lancamento
from financeiro.repositorio_lancamento import LancamentoNaoEncontradoError, RepositorioLancamento
from financeiro.repositorio_lancamento_memoria import RepositorioLancamentoMemoria


@pytest.fixture
def repositorio() -> RepositorioLancamento:
    return RepositorioLancamentoMemoria()


def criar_lancamento(descricao: str, dia: date) -> Lancamento:
    categoria = Categoria("Renda", "Receita")
    return Lancamento(descricao, 100.0, dia, categoria)


class TestRepositorioLancamento:

    def test_adicionar_atribui_identidade_unica(self, repositorio: RepositorioLancamento) -> None:
        primeiro = criar_lancamento("Salario", date(2026, 8, 1))
        segundo = criar_lancamento("Bonus", date(2026, 8, 2))

        repositorio.adicionar(primeiro)
        repositorio.adicionar(segundo)

        assert primeiro.id == 1
        assert segundo.id == 2

    def test_obter_retorna_lancamento_guardado(self, repositorio: RepositorioLancamento) -> None:
        lancamento = criar_lancamento("Salario", date(2026, 8, 1))
        repositorio.adicionar(lancamento)

        assert repositorio.obter(lancamento.id) is lancamento

    def test_obter_lancamento_inexistente_lanca_excecao(
        self,
        repositorio: RepositorioLancamento,
    ) -> None:
        with pytest.raises(LancamentoNaoEncontradoError, match="Lancamento 99 nao encontrado"):
            repositorio.obter(99)

    def test_listar_retorna_copia_dos_lancamentos(self, repositorio: RepositorioLancamento) -> None:
        lancamento = criar_lancamento("Salario", date(2026, 8, 1))
        repositorio.adicionar(lancamento)

        lancamentos = repositorio.listar()
        lancamentos.clear()

        assert repositorio.listar() == [lancamento]

    def test_listar_por_periodo_inclui_as_datas_limite(self, repositorio: RepositorioLancamento) -> None:
        inicio = date(2026, 8, 1)
        fim = date(2026, 8, 31)
        primeiro = criar_lancamento("Inicio", inicio)
        meio = criar_lancamento("Meio", date(2026, 8, 15))
        ultimo = criar_lancamento("Fim", fim)
        fora_periodo = criar_lancamento("Julho", date(2026, 7, 31))
        for lancamento in [primeiro, meio, ultimo, fora_periodo]:
            repositorio.adicionar(lancamento)

        encontrados = repositorio.listar_por_periodo(inicio, fim)

        assert encontrados == [primeiro, meio, ultimo]

    def test_periodo_invertido_lanca_excecao(self, repositorio: RepositorioLancamento) -> None:
        with pytest.raises(ValueError, match="Data inicial nao pode ser posterior a data final"):
            repositorio.listar_por_periodo(date(2026, 8, 31), date(2026, 8, 1))

from datetime import date

from financeiro.aplicacao.listar_lancamentos import ListarLancamentos
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria


def test_lista_lancamentos_registrados():
    repositorio = RepositorioLancamentoMemoria()
    lancamento = Lancamento("Salario", 1000, date(2026, 8, 1), Categoria("Renda", "Receita"))
    repositorio.adicionar(lancamento)

    encontrados = ListarLancamentos(repositorio).executar()

    assert len(encontrados) == 1
    assert encontrados[0].id == lancamento.id
    assert encontrados[0].descricao == lancamento.descricao


def test_lista_vazia_quando_nao_ha_lancamentos():
    assert ListarLancamentos(RepositorioLancamentoMemoria()).executar() == []

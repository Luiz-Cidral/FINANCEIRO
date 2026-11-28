import sqlite3
from datetime import date

import pytest

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import LancamentoNaoEncontradoError, RepositorioLancamento
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.infraestrutura.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite
from financeiro.infraestrutura.esquema_sqlite import criar_esquema


@pytest.fixture(params=["memoria", "sqlite"])
def repositorio(request, tmp_path) -> RepositorioLancamento:
    if request.param == "memoria":
        return RepositorioLancamentoMemoria()

    conexao = sqlite3.connect(tmp_path / "financeiro.db")
    criar_esquema(conexao)
    return RepositorioLancamentoSQLite(conexao)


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

        encontrado = repositorio.obter(lancamento.id)
        assert encontrado.id == lancamento.id
        assert encontrado.descricao == lancamento.descricao
        assert encontrado.valor == lancamento.valor
        assert encontrado.data == lancamento.data
        assert encontrado.categoria.nome == lancamento.categoria.nome
        assert encontrado.categoria.tipo == lancamento.categoria.tipo
        assert encontrado.situacao == "Pendente"

    def test_atualizar_persiste_nova_situacao(self, repositorio: RepositorioLancamento) -> None:
        lancamento = criar_lancamento("Salario", date(2026, 8, 1))
        repositorio.adicionar(lancamento)
        lancamento.conciliar()

        assert repositorio.obter(lancamento.id).situacao == "Pendente"

        repositorio.atualizar(lancamento)

        assert repositorio.obter(lancamento.id).situacao == "Conciliado"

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

        assert len(repositorio.listar()) == 1
        assert repositorio.listar()[0].descricao == lancamento.descricao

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

        assert [lancamento.descricao for lancamento in encontrados] == ["Inicio", "Meio", "Fim"]

    def test_periodo_invertido_lanca_excecao(self, repositorio: RepositorioLancamento) -> None:
        with pytest.raises(ValueError, match="Data inicial nao pode ser posterior a data final"):
            repositorio.listar_por_periodo(date(2026, 8, 31), date(2026, 8, 1))


def test_lancamentos_sqlite_sobrevivem_ao_reinicio(tmp_path) -> None:
    caminho_banco = tmp_path / "financeiro.db"
    conexao = sqlite3.connect(caminho_banco)
    criar_esquema(conexao)
    repositorio = RepositorioLancamentoSQLite(conexao)
    primeiro = criar_lancamento("Salario", date(2026, 8, 1))
    segundo = criar_lancamento("Bonus", date(2026, 8, 2))
    repositorio.adicionar(primeiro)
    repositorio.adicionar(segundo)
    repositorio.fechar()

    conexao_nova = sqlite3.connect(caminho_banco)
    repositorio_novo = RepositorioLancamentoSQLite(conexao_nova)
    relidos = repositorio_novo.listar()

    assert [lancamento.descricao for lancamento in relidos] == ["Salario", "Bonus"]
    assert [lancamento.id for lancamento in relidos] == [primeiro.id, segundo.id]
    assert relidos[0].data == date(2026, 8, 1)
    repositorio_novo.fechar()


def test_esquema_adiciona_situacao_a_banco_antigo(tmp_path) -> None:
    conexao = sqlite3.connect(tmp_path / "financeiro_antigo.db")
    conexao.execute(
        "CREATE TABLE lancamento ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, descricao TEXT NOT NULL, valor REAL NOT NULL, "
        "data TEXT NOT NULL, categoria_nome TEXT NOT NULL, categoria_tipo TEXT NOT NULL)"
    )
    conexao.execute(
        "INSERT INTO lancamento "
        "(descricao, valor, data, categoria_nome, categoria_tipo) "
        "VALUES ('Salario', 1000, '2026-08-01', 'Renda', 'Receita')"
    )
    conexao.commit()

    criar_esquema(conexao)
    lancamento = RepositorioLancamentoSQLite(conexao).obter(1)

    assert lancamento.situacao == "Pendente"
    conexao.close()

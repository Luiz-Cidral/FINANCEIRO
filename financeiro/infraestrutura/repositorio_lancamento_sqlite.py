import sqlite3
from datetime import date

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import LancamentoNaoEncontradoError, RepositorioLancamento


class RepositorioLancamentoSQLite(RepositorioLancamento):
    # Traduz os lancamentos entre os objetos do dominio e as linhas do SQLite.

    def __init__(self, conexao: sqlite3.Connection) -> None:
        self._conexao = conexao

    def adicionar(self, lancamento: Lancamento) -> None:
        if lancamento.id is not None:
            raise ValueError("Lancamento ja possui identidade")

        with self._conexao:
            cursor = self._conexao.execute(
                "INSERT INTO lancamento "
                "(descricao, valor, data, categoria_nome, categoria_tipo, situacao) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (
                    lancamento.descricao,
                    lancamento.valor,
                    lancamento.data.isoformat(),
                    lancamento.categoria.nome,
                    lancamento.categoria.tipo,
                    lancamento.situacao,
                ),
            )
        lancamento.atribuir_id(cursor.lastrowid)

    def atualizar(self, lancamento: Lancamento) -> None:
        if lancamento.id is None:
            raise LancamentoNaoEncontradoError("Lancamento nao encontrado para atualizacao")
        with self._conexao:
            cursor = self._conexao.execute(
                "UPDATE lancamento SET situacao = ? WHERE id = ?",
                (lancamento.situacao, lancamento.id),
            )
        if cursor.rowcount == 0:
            raise LancamentoNaoEncontradoError(
                f"Lancamento {lancamento.id} nao encontrado para atualizacao"
            )

    def obter(self, id: int) -> Lancamento:
        linha = self._conexao.execute(
            "SELECT id, descricao, valor, data, categoria_nome, categoria_tipo, situacao "
            "FROM lancamento WHERE id = ?",
            (id,),
        ).fetchone()
        if linha is None:
            raise LancamentoNaoEncontradoError(f"Lancamento {id} nao encontrado")
        return self._reconstituir(linha)

    def listar(self) -> list[Lancamento]:
        linhas = self._conexao.execute(
            "SELECT id, descricao, valor, data, categoria_nome, categoria_tipo, situacao "
            "FROM lancamento ORDER BY id"
        ).fetchall()
        return [self._reconstituir(linha) for linha in linhas]

    def listar_por_periodo(self, inicio: date, fim: date) -> list[Lancamento]:
        if inicio > fim:
            raise ValueError("Data inicial nao pode ser posterior a data final")

        linhas = self._conexao.execute(
            "SELECT id, descricao, valor, data, categoria_nome, categoria_tipo, situacao "
            "FROM lancamento WHERE data BETWEEN ? AND ? ORDER BY id",
            (inicio.isoformat(), fim.isoformat()),
        ).fetchall()
        return [self._reconstituir(linha) for linha in linhas]

    @staticmethod
    def _reconstituir(linha: tuple) -> Lancamento:
        id, descricao, valor, data_lancamento, categoria_nome, categoria_tipo, situacao = linha
        lancamento = Lancamento(
            descricao,
            valor,
            date.fromisoformat(data_lancamento),
            Categoria(categoria_nome, categoria_tipo),
            situacao,
        )
        lancamento.atribuir_id(id)
        return lancamento

    def fechar(self) -> None:
        self._conexao.close()

from datetime import date

from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import LancamentoNaoEncontradoError, RepositorioLancamento


class RepositorioLancamentoMemoria(RepositorioLancamento):
    # Guarda os lancamentos em um dicionario durante a execucao do programa.

    def __init__(self) -> None:
        self._lancamentos: dict[int, Lancamento] = {}
        self._proximo_id = 1

    def adicionar(self, lancamento: Lancamento) -> None:
        if lancamento.id is not None:
            raise ValueError("Lancamento ja possui identidade")

        lancamento.atribuir_id(self._proximo_id)
        self._lancamentos[self._proximo_id] = self._copiar(lancamento)
        self._proximo_id += 1

    def obter(self, id: int) -> Lancamento:
        if id not in self._lancamentos:
            raise LancamentoNaoEncontradoError(f"Lancamento {id} nao encontrado")

        return self._copiar(self._lancamentos[id])

    def atualizar(self, lancamento: Lancamento) -> None:
        if lancamento.id is None or lancamento.id not in self._lancamentos:
            raise LancamentoNaoEncontradoError("Lancamento nao encontrado para atualizacao")
        self._lancamentos[lancamento.id] = self._copiar(lancamento)

    def listar(self) -> list[Lancamento]:
        return [self._copiar(lancamento) for lancamento in self._lancamentos.values()]

    def listar_por_periodo(self, inicio: date, fim: date) -> list[Lancamento]:
        if inicio > fim:
            raise ValueError("Data inicial nao pode ser posterior a data final")

        return [
            self._copiar(lancamento)
            for lancamento in self._lancamentos.values()
            if inicio <= lancamento.data <= fim
        ]

    @staticmethod
    def _copiar(lancamento: Lancamento) -> Lancamento:
        copia = Lancamento(
            lancamento.descricao,
            lancamento.valor,
            lancamento.data,
            Categoria(lancamento.categoria.nome, lancamento.categoria.tipo),
            lancamento.situacao,
        )
        if lancamento.id is not None:
            copia.atribuir_id(lancamento.id)
        return copia

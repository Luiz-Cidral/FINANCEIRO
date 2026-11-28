from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento
from financeiro.aplicacao.barramento_eventos import BarramentoEventos


class RegistrarLancamento:
    """Caso de uso: guardar um lancamento financeiro."""

    def __init__(
        self,
        repositorio_lancamento: RepositorioLancamento,
        barramento: BarramentoEventos,
    ) -> None:
        self._repositorio_lancamento = repositorio_lancamento
        self._barramento = barramento

    def executar(self, lancamento: Lancamento) -> Lancamento:
        self._repositorio_lancamento.adicionar(lancamento)
        if lancamento.id is None:
            raise ValueError("O repositorio deve atribuir identidade ao lancamento")
        self._barramento.publicar(LancamentoRegistrado(lancamento.id))
        return lancamento

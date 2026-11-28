from financeiro.aplicacao.registro_auditoria import RegistroAuditoria
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class RegistrarAuditoria:
    """Registra os dados de um lancamento quando ele e criado."""

    def __init__(
        self,
        registro: RegistroAuditoria,
        repositorio_lancamento: RepositorioLancamento,
    ) -> None:
        self._registro = registro
        self._repositorio_lancamento = repositorio_lancamento

    def __call__(self, evento: LancamentoRegistrado) -> None:
        lancamento = self._repositorio_lancamento.obter(evento.lancamento_id)
        self._registro.registrar(
            f"LancamentoRegistrado: lancamento {lancamento.id}, {lancamento.descricao}, "
            f"R$ {lancamento.valor:.2f}, {lancamento.categoria.nome} ({lancamento.categoria.tipo})"
        )

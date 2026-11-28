from financeiro.aplicacao.leitor import Leitor
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento


class ImportarExtrato:
    """Caso de uso: ler um extrato e guardar seus lancamentos."""

    def __init__(self, repositorio_lancamento: RepositorioLancamento) -> None:
        self._repositorio_lancamento = repositorio_lancamento

    def executar(self, caminho: str, leitor: Leitor) -> list[Lancamento]:
        lancamentos = leitor.ler(caminho)
        for lancamento in lancamentos:
            self._repositorio_lancamento.adicionar(lancamento)
        return lancamentos

from financeiro.aplicacao.leitor import Leitor
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.dominio.lancamento import Lancamento


class ImportarExtrato:
    """Caso de uso: ler um extrato e guardar seus lancamentos."""

    def __init__(self, registrar_lancamento: RegistrarLancamento) -> None:
        self._registrar_lancamento = registrar_lancamento

    def executar(self, caminho: str, leitor: Leitor) -> list[Lancamento]:
        lancamentos = leitor.ler(caminho)
        for lancamento in lancamentos:
            self._registrar_lancamento.executar(lancamento)
        return lancamentos

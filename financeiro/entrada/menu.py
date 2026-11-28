from collections.abc import Callable
from datetime import date

from financeiro.aplicacao.sistema import AplicacaoFinanceira
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.repositorio_lancamento import LancamentoNaoEncontradoError


Entrada = Callable[[str], str]
Saida = Callable[[str], None]


class MenuFinanceiro:
    """Menu de terminal que encaminha as escolhas aos casos de uso."""

    def __init__(
        self,
        aplicacao: AplicacaoFinanceira,
        entrada: Entrada = input,
        saida: Saida = print,
    ) -> None:
        self._aplicacao = aplicacao
        self._entrada = entrada
        self._saida = saida

    def executar(self) -> None:
        while True:
            self._saida("\n1 - Registrar lancamento")
            self._saida("2 - Listar lancamentos")
            self._saida("3 - Gerar relatorio mensal")
            self._saida("4 - Consultar alertas de orcamento")
            self._saida("5 - Consultar auditoria")
            self._saida("6 - Conciliar lancamento pendente")
            self._saida("7 - Cancelar lancamento pendente")
            self._saida("0 - Sair")
            try:
                opcao = self._entrada("Escolha uma opcao: ").strip()
                if opcao == "0":
                    self._saida("Sistema encerrado.")
                    return
                acoes = {
                    "1": self._registrar_lancamento,
                    "2": self._listar_lancamentos,
                    "3": self._gerar_relatorio,
                    "4": self._listar_alertas,
                    "5": self._listar_auditoria,
                    "6": self._conciliar_lancamento,
                    "7": self._cancelar_lancamento,
                }
                acao = acoes.get(opcao)
                if acao is None:
                    self._saida("Opcao invalida.")
                else:
                    acao()
            except (ValueError, OSError, LancamentoNaoEncontradoError) as erro:
                self._saida(f"Erro: {erro}")
            except EOFError:
                self._saida("Entrada encerrada. Sistema finalizado.")
                return

    def _registrar_lancamento(self) -> None:
        descricao = self._entrada("Descricao: ")
        valor = float(self._entrada("Valor: ").replace(",", "."))
        data_lancamento = date.fromisoformat(self._entrada("Data (AAAA-MM-DD): "))
        nome_categoria = self._entrada("Categoria: ")
        tipo = self._entrada("Tipo (Receita/Despesa): ")
        lancamento = Lancamento(descricao, valor, data_lancamento, Categoria(nome_categoria, tipo))
        self._aplicacao.registrar_lancamento.executar(lancamento)
        self._saida(f"Lancamento {lancamento.id} registrado com sucesso.")

    def _listar_lancamentos(self) -> None:
        lancamentos = self._aplicacao.listar_lancamentos.executar()
        if not lancamentos:
            self._saida("Nenhum lancamento registrado.")
            return
        for item in lancamentos:
            self._saida(
                f"{item.id} | {item.data.isoformat()} | {item.descricao} | "
                f"R$ {item.valor:.2f} | {item.categoria.nome} ({item.categoria.tipo}) | "
                f"{item.situacao}"
            )

    def _gerar_relatorio(self) -> None:
        mes = int(self._entrada("Mes (1-12): "))
        ano = int(self._entrada("Ano: "))
        caminho = self._entrada("Arquivo de saida (ex.: relatorio.csv): ")
        relatorio = self._aplicacao.gerar_relatorio_mensal.executar(mes, ano, caminho)
        resumo = relatorio.gerar_resumo()
        self._saida(
            f"Relatorio {resumo['periodo']} salvo em {caminho}. "
            f"Saldo final: R$ {resumo['saldo_final']:.2f}"
        )

    def _listar_alertas(self) -> None:
        alertas = self._aplicacao.listar_alertas_orcamento.executar()
        if not alertas:
            self._saida("Nenhum alerta de orcamento.")
            return
        for alerta in alertas:
            self._saida(alerta)

    def _listar_auditoria(self) -> None:
        entradas = self._aplicacao.listar_auditoria.executar()
        if not entradas:
            self._saida("Nenhuma entrada de auditoria.")
            return
        for entrada in entradas:
            self._saida(entrada)

    def _conciliar_lancamento(self) -> None:
        lancamento_id = int(self._entrada("Id do lancamento: "))
        lancamento = self._aplicacao.conciliar_lancamento.executar(lancamento_id)
        self._saida(f"Lancamento {lancamento.id} conciliado.")

    def _cancelar_lancamento(self) -> None:
        lancamento_id = int(self._entrada("Id do lancamento: "))
        lancamento = self._aplicacao.cancelar_lancamento.executar(lancamento_id)
        self._saida(f"Lancamento {lancamento.id} cancelado.")

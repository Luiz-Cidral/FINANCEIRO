from dataclasses import dataclass

from financeiro.aplicacao.barramento_eventos import BarramentoEventos
from financeiro.aplicacao.gerar_relatorio_mensal import GerarRelatorioMensal
from financeiro.aplicacao.importar_extrato import ImportarExtrato
from financeiro.aplicacao.manipuladores.alertar_orcamento_excedido import AlertarOrcamentoExcedido
from financeiro.aplicacao.registro_auditoria import RegistroAuditoria
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.aplicacao.listar_lancamentos import ListarLancamentos


@dataclass
class AplicacaoFinanceira:
    # Pacote com os casos de uso disponibilizados para quem usa o sistema.

    importar_extrato: ImportarExtrato
    gerar_relatorio_mensal: GerarRelatorioMensal
    registrar_lancamento: RegistrarLancamento
    listar_lancamentos: ListarLancamentos
    alertas_orcamento: AlertarOrcamentoExcedido
    barramento: BarramentoEventos
    auditoria: RegistroAuditoria

from financeiro.dominio.fechamento import Fechamento


class Extrato:
    #Resume os fechamentos de um período e calcula o relatório final

    def __init__(self, mes: int, ano: int, fechamento: Fechamento) -> None:
        if fechamento.mes != mes or fechamento.ano != ano:
            raise ValueError("O fechamento fornecido nao corresponde ao periodo do extrato")

        self._mes = mes
        self._ano = ano
        self._fechamento = fechamento

    def gerar_resumo(self) -> dict:
        #Retorna uma estrutura com a contagem totais de crédito, débito e saldo final
        total_lancamentos = len(self._fechamento.lancamentos)
        if total_lancamentos == 0:
            raise ValueError("Nao e possivel gerar extrato sem lancamentos no periodo")

        return {"periodo": f"{self._mes:02d}/{self._ano}","total_lancamentos": total_lancamentos, 
        "total_creditos": self._fechamento.total_receitas, "total_debitos": self._fechamento.total_despesas, 
        "saldo_final": self._fechamento.resultado_periodo}
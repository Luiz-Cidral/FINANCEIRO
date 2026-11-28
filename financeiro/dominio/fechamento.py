from financeiro.dominio.lancamento import Lancamento


class Fechamento:
    #Consolida os lançamentos de um determinado mês e ano.

    def __init__(self, mes: int, ano: int, lancamentos: list[Lancamento]) -> None:
        if not 1 <= mes <= 12:
            raise ValueError("Mes deve estar entre 1 e 12")
        if ano < 2000:
            raise ValueError("Ano invalido")

        self._mes = mes
        self._ano = ano
        self._lancamentos = [
            lancamento for lancamento in lancamentos if lancamento.situacao != "Cancelado"
        ]

    @property
    def mes(self) -> int:
        return self._mes

    @property
    def ano(self) -> int:
        return self._ano

    @property
    def lancamentos(self) -> list[Lancamento]:
        return list(self._lancamentos)

    @property
    def total_receitas(self) -> float:
        #Soma o valor das entradas no período
        return sum(item.valor for item in self._lancamentos if item.categoria.tipo == "Receita")

    @property
    def total_despesas(self) -> float:
        #Soma o valor das saídas no período
        return sum(item.valor for item in self._lancamentos if item.categoria.tipo == "Despesa")

    @property
    def resultado_periodo(self) -> float:
        #Diferença líquida entre entradas e saídas do mês
        return self.total_receitas - self.total_despesas

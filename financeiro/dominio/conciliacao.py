from financeiro.dominio.lancamento import Lancamento


class Conciliacao:
    #Valida a invariante contábil entre dois conjuntos de lançamentos
    # Se o que saiu é o mesmo que entrou

    def __init__(self, lancamentos_debito: list[Lancamento], lancamentos_credito: list[Lancamento]) -> None:
        self._debitos = list(lancamentos_debito)
        self._creditos = list(lancamentos_credito)

    def calcular_total_debitos(self) -> float:
        return sum(item.valor for item in self._debitos)

    def calcular_total_creditos(self) -> float:
        return sum(item.valor for item in self._creditos)

    def validar(self) -> bool:

        total_deb = self.calcular_total_debitos()
        total_cred = self.calcular_total_creditos()

        if total_deb != total_cred:
            raise ValueError(
                f"Conciliacao falhou! Total de debitos (R$ {total_deb:.2f}) "
                f"nao bate com total de creditos (R$ {total_cred:.2f})."
            )
        return True
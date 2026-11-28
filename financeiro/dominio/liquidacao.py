from datetime import date

from financeiro.dominio.cupom import Cupom
from financeiro.dominio.estrategia_tarifa import EstrategiaTarifa


class Liquidacao:
    # Calcula o valor final de uma conta ou obrigacao financeira.

    def __init__(self, valor: float, data: date) -> None:
        if valor <= 0:
            raise ValueError("Valor da liquidacao deve ser maior que zero")

        self._valor = valor
        self._data = data

    def calcular_valor_final(
        self,
        cupom: Cupom | None = None,
        estrategia_tarifa: EstrategiaTarifa | None = None,
    ) -> float:
        valor = self._valor
        if cupom is not None:
            valor -= cupom.calcular_desconto(valor, self._data)

        if estrategia_tarifa is not None:
            valor += estrategia_tarifa.calcular_tarifa(valor)

        return valor

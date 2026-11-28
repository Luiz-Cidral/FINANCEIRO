from financeiro.dominio.estrategia_rendimento import EstrategiaRendimento


class Aplicacao:
    # Guarda o valor aplicado e a estrategia usada para calcular seu rendimento.

    def __init__(self, valor_aplicado: float, estrategia: EstrategiaRendimento) -> None:
        if valor_aplicado <= 0:
            raise ValueError("Valor aplicado deve ser maior que zero")

        self._valor_aplicado = valor_aplicado
        self._estrategia = estrategia

    @property
    def valor_aplicado(self) -> float:
        return self._valor_aplicado

    def calcular_rendimento(self, tempo: float) -> float:
        if tempo <= 0:
            raise ValueError("Tempo deve ser maior que zero")

        return self._estrategia.calcular_rendimento(self._valor_aplicado, tempo)

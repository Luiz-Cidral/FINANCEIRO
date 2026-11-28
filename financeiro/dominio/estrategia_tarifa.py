from abc import ABC, abstractmethod


class EstrategiaTarifa(ABC):
    # Define o contrato das estrategias de tarifa financeira.

    @abstractmethod
    def calcular_tarifa(self, valor: float) -> float:
        pass


class TarifaFixa(EstrategiaTarifa):
    # Cobra a mesma tarifa em cada operacao.

    def __init__(self, valor_tarifa: float) -> None:
        if valor_tarifa < 0:
            raise ValueError("Valor da tarifa nao pode ser negativo")

        self._valor_tarifa = valor_tarifa

    def calcular_tarifa(self, valor: float) -> float:
        if valor < 0:
            raise ValueError("Valor nao pode ser negativo")

        return self._valor_tarifa


class TarifaGratisAcimaDe(EstrategiaTarifa):
    # Isenta a tarifa quando a operacao alcanca o valor minimo.

    def __init__(self, valor_minimo: float, valor_tarifa: float) -> None:
        if valor_minimo < 0:
            raise ValueError("Valor minimo nao pode ser negativo")
        if valor_tarifa < 0:
            raise ValueError("Valor da tarifa nao pode ser negativo")

        self._valor_minimo = valor_minimo
        self._valor_tarifa = valor_tarifa

    def calcular_tarifa(self, valor: float) -> float:
        if valor < 0:
            raise ValueError("Valor nao pode ser negativo")

        if valor >= self._valor_minimo:
            return 0.0
        return self._valor_tarifa

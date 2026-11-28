from abc import ABC, abstractmethod


class EstrategiaDesconto(ABC):
    # Define o contrato das estrategias de desconto.

    @abstractmethod
    def calcular_desconto(self, valor: float) -> float:
        pass


class SemDesconto(EstrategiaDesconto):
    # Mantem o valor sem desconto.

    def calcular_desconto(self, valor: float) -> float:
        return 0.0


class DescontoPercentual(EstrategiaDesconto):
    # Calcula um desconto percentual sobre o valor.

    def __init__(self, percentual: float) -> None:
        if percentual < 0 or percentual > 100:
            raise ValueError("Percentual deve estar entre zero e cem")

        self._percentual = percentual

    def calcular_desconto(self, valor: float) -> float:
        if valor < 0:
            raise ValueError("Valor nao pode ser negativo")

        return valor * self._percentual / 100


class DescontoFixo(EstrategiaDesconto):
    # Calcula um desconto de valor fixo, limitado ao valor informado.

    def __init__(self, valor_desconto: float) -> None:
        if valor_desconto < 0:
            raise ValueError("Valor do desconto nao pode ser negativo")

        self._valor_desconto = valor_desconto

    def calcular_desconto(self, valor: float) -> float:
        if valor < 0:
            raise ValueError("Valor nao pode ser negativo")

        return min(self._valor_desconto, valor)

from abc import ABC, abstractmethod


class EstrategiaCorrecaoMonetaria(ABC):
    # Define o contrato das estrategias de correcao monetaria.

    @abstractmethod
    def calcular_valor_corrigido(self, valor: float, tempo: float) -> float:
        pass


class CorrecaoIPCA(EstrategiaCorrecaoMonetaria):
    # Aplica uma taxa de correcao composta ao valor.

    def __init__(self, taxa_mensal: float) -> None:
        if taxa_mensal < 0:
            raise ValueError("Taxa mensal nao pode ser negativa")

        self._taxa_mensal = taxa_mensal

    def calcular_valor_corrigido(self, valor: float, tempo: float) -> float:
        if valor <= 0:
            raise ValueError("Valor deve ser maior que zero")
        if tempo <= 0:
            raise ValueError("Tempo deve ser maior que zero")

        return valor * (1 + self._taxa_mensal / 100) ** tempo


class CorrecaoINPC(EstrategiaCorrecaoMonetaria):
    # Aplica uma taxa de correcao composta ao valor.

    def __init__(self, taxa_mensal: float) -> None:
        if taxa_mensal < 0:
            raise ValueError("Taxa mensal nao pode ser negativa")

        self._taxa_mensal = taxa_mensal

    def calcular_valor_corrigido(self, valor: float, tempo: float) -> float:
        if valor <= 0:
            raise ValueError("Valor deve ser maior que zero")
        if tempo <= 0:
            raise ValueError("Tempo deve ser maior que zero")

        return valor * (1 + self._taxa_mensal / 100) ** tempo

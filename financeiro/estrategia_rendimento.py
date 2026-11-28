from abc import ABC, abstractmethod


class EstrategiaRendimento(ABC):
    # Define o contrato que as estrategias de rendimento devem seguir.

    @abstractmethod
    def calcular_rendimento(self, valor_aplicado: float, tempo: float) -> float:
        pass


class RendimentoPoupanca(EstrategiaRendimento):
    # Calcula o rendimento da poupanca para um periodo.

    def __init__(self, taxa_mensal: float) -> None:
        if taxa_mensal < 0:
            raise ValueError("Taxa mensal nao pode ser negativa")

        self._taxa_mensal = taxa_mensal

    def calcular_rendimento(self, valor_aplicado: float, tempo: float) -> float:
        if valor_aplicado <= 0:
            raise ValueError("Valor aplicado deve ser maior que zero")
        if tempo <= 0:
            raise ValueError("Tempo deve ser maior que zero")

        return valor_aplicado * (self._taxa_mensal / 100) * tempo


class RendimentoCDBPreFixado(EstrategiaRendimento):
    # Calcula o rendimento do CDB pela taxa definida na aplicacao.

    def __init__(self, taxa_contratada: float) -> None:
        if taxa_contratada < 0:
            raise ValueError("Taxa contratada nao pode ser negativa")

        self._taxa_contratada = taxa_contratada

    def calcular_rendimento(self, valor_aplicado: float, tempo: float) -> float:
        if valor_aplicado <= 0:
            raise ValueError("Valor aplicado deve ser maior que zero")
        if tempo <= 0:
            raise ValueError("Tempo deve ser maior que zero")

        valor_total = valor_aplicado * (1 + self._taxa_contratada / 100) ** tempo
        return valor_total - valor_aplicado

from abc import ABC, abstractmethod

class EstrategiaCalculo(ABC):
    
    @abstractmethod
    def calcular_acrescimo(self, valor_inicial: float, meses: int) -> float:
        """Calcula o valor gerado (juros/rendimento/correção) no período."""
        pass


class RendimentoPoupanca(EstrategiaCalculo):
    def calcular_acrescimo(self, valor_inicial: float, meses: int) -> float:
        # Poupança rendendo 0.5% ao mês fixo
        taxa = 0.005 
        return valor_inicial * ((1 + taxa) ** meses) - valor_inicial

class RendimentoCDBPre(EstrategiaCalculo):
    def __init__(self, taxa_mensal: float):
        self._taxa = taxa_mensal
        
    def calcular_acrescimo(self, valor_inicial: float, meses: int) -> float:
        return valor_inicial * ((1 + self._taxa) ** meses) - valor_inicial


class JurosSimples(EstrategiaCalculo):
    def __init__(self, taxa_mensal: float):
        self._taxa = taxa_mensal
        
    def calcular_acrescimo(self, valor_inicial: float, meses: int) -> float:
        return valor_inicial * self._taxa * meses


class CorrecaoFixaIPCA(EstrategiaCalculo):
    def __init__(self, ipca_acumulado: float):
        self._ipca = ipca_acumulado
        
    def calcular_acrescimo(self, valor_inicial: float, meses: int) -> float:
        # Aplica a correção da inflação diretamente sobre o valor, independente de meses
        return valor_inicial * self._ipca
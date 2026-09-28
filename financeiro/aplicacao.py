from financeiro.estrategia_rendimento import EstrategiaCalculo

class Aplicacao:

    def __init__(self, nome: str, valor_investido: float, estrategia: EstrategiaCalculo) -> None:
        if valor_investido <= 0:
            raise ValueError("O valor investido deve ser estritamente positivo")
            
        self._nome = nome
        self._valor_investido = valor_investido
        # A estratégia é injetada e guardada como atributo
        self._estrategia = estrategia 

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def valor_investido(self) -> float:
        return self._valor_investido

    def calcular_saldo_projetado(self, meses: int) -> float:
        """Calcula o valor final após o tempo informado, usando a estratégia injetada."""
        if meses < 0:
            raise ValueError("O tempo em meses não pode ser negativo")
            
        rendimento = self._estrategia.calcular_acrescimo(self._valor_investido, meses)
        return self._valor_investido + rendimento
from financeiro.dominio.categoria import CategoriaFinanceira


class Orcamento:
    #Acompanha limites de gastos para determinada categoria

    def __init__(self, categoria: CategoriaFinanceira, limite_maximo: float) -> None:
        if limite_maximo <= 0:
            raise ValueError("Limite maximo deve ser maior que zero")
        if categoria.tipo != "Despesa":
            raise ValueError("Orcamentos so podem ser aplicados a categorias de Despesa")

        self._categoria = categoria
        self._limite_maximo = limite_maximo

    @property
    def categoria(self) -> CategoriaFinanceira:
        return self._categoria

    @property
    def limite_maximo(self) -> float:
        return self._limite_maximo

    def excedeu_limite(self, total_gasto: float) -> bool:
        return total_gasto > self._limite_maximo

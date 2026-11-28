from datetime import date

from financeiro.dominio.estrategia_desconto import EstrategiaDesconto


class Cupom:
    # Guarda uma estrategia de desconto e o periodo em que pode ser usada.

    def __init__(
        self,
        codigo: str,
        data_inicio: date,
        data_fim: date,
        estrategia: EstrategiaDesconto,
    ) -> None:
        if not codigo.strip():
            raise ValueError("Codigo do cupom nao pode ser vazio")
        if data_fim < data_inicio:
            raise ValueError("Data final nao pode ser anterior a data inicial")

        self._codigo = codigo.strip()
        self._data_inicio = data_inicio
        self._data_fim = data_fim
        self._estrategia = estrategia

    @property
    def codigo(self) -> str:
        return self._codigo

    def calcular_desconto(self, valor: float, data_uso: date) -> float:
        if data_uso < self._data_inicio or data_uso > self._data_fim:
            raise ValueError("Cupom fora do periodo de validade")

        return self._estrategia.calcular_desconto(valor)

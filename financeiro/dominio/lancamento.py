from datetime import date
from financeiro.dominio.categoria import Categoria


class Lancamento:

    def __init__(self, descricao: str, valor: float, data_lancamento: date, categoria: Categoria) -> None:
        if valor <= 0:
            raise ValueError("Valor da movimentacao deve ser estritamente positivo")
        if not descricao.strip():
            raise ValueError("Descricao nao pode ser vazia")

        self._descricao = descricao.strip()
        self._valor = valor
        self._data = data_lancamento
        self._categoria = categoria
        self._id: int | None = None

    @property
    def id(self) -> int | None:
        return self._id

    def atribuir_id(self, id: int) -> None:
        # A identidade e definida uma unica vez por quem guarda o lancamento.
        if self._id is not None:
            raise ValueError("Lancamento ja possui identidade")
        if id <= 0:
            raise ValueError("Id deve ser maior que zero")

        self._id = id

    @property
    def descricao(self) -> str:
        return self._descricao

    @property
    def valor(self) -> float:
        return self._valor

    @property
    def data(self) -> date:
        return self._data

    @property
    def categoria(self) -> Categoria:
        return self._categoria

    def obter_valor_liquido(self) -> float:
        #Retorna o valor positivo para Receitas e negativo para Despesas
        if self._categoria.tipo == "Despesa":
            return -self._valor
        return self._valor

from financeiro.dominio.lancamento import Lancamento


class Conta:

    def __init__(self, nome: str, saldo_inicial: float = 0.0) -> None:
        if not nome.strip():
            raise ValueError("Nome da conta nao pode ser vazio")

        self._nome = nome.strip()
        self._saldo_inicial = saldo_inicial
        self._lancamentos: list[Lancamento] = []

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def saldo_inicial(self) -> float:
        return self._saldo_inicial

    @property
    def lancamentos(self) -> list[Lancamento]:
        # Retorna uma cópia da lista para garantir encapsulamento.
        # Garante que caso seja apagado, eu possua uma cópia protegida.
        return list(self._lancamentos)

    def adicionar_lancamento(self, lancamento: Lancamento) -> None:
        self._lancamentos.append(lancamento)

    def remover_lancamento(self, lancamento: Lancamento) -> None:
        if lancamento in self._lancamentos:
            self._lancamentos.remove(lancamento)

    def calcular_saldo(self) -> float:
        # Calcula o saldo considerando o saldo inicial e as movimentações.
        total_movimentacoes = sum(item.obter_valor_liquido() for item in self._lancamentos)
        return self._saldo_inicial + total_movimentacoes
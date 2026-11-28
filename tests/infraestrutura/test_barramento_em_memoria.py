from dataclasses import dataclass

from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.infraestrutura.barramento_em_memoria import BarramentoEmMemoria


@dataclass(frozen=True)
class OutroEvento:
    valor: str


def test_entrega_evento_a_manipuladores_inscritos_no_tipo_exato() -> None:
    barramento = BarramentoEmMemoria()
    lancamentos: list[LancamentoRegistrado] = []
    outros: list[OutroEvento] = []
    barramento.inscrever(LancamentoRegistrado, lancamentos.append)
    barramento.inscrever(OutroEvento, outros.append)

    barramento.publicar(LancamentoRegistrado(5))

    assert lancamentos == [LancamentoRegistrado(5)]
    assert outros == []

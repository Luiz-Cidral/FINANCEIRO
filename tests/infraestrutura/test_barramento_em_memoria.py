from dataclasses import dataclass

import pytest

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


def test_sem_callback_a_falha_e_repassada_e_interrompe_entrega() -> None:
    barramento = BarramentoEmMemoria()
    chamadas: list[str] = []

    def falhar(evento: object) -> None:
        raise RuntimeError("erro no manipulador")

    barramento.inscrever(OutroEvento, falhar)
    barramento.inscrever(OutroEvento, lambda evento: chamadas.append("depois"))
    with pytest.raises(RuntimeError, match="erro no manipulador"):
        barramento.publicar(OutroEvento("teste"))
    assert chamadas == []


def test_callback_registra_falha_e_barramento_continua() -> None:
    falhas: list[tuple[object, object, Exception]] = []
    chamadas: list[str] = []
    barramento = BarramentoEmMemoria(ao_falhar=lambda evento, manipulador, erro: falhas.append(
        (evento, manipulador, erro)
    ))

    def falhar(evento: object) -> None:
        raise RuntimeError("erro no manipulador")

    barramento.inscrever(OutroEvento, falhar)
    barramento.inscrever(OutroEvento, lambda evento: chamadas.append("depois"))
    evento = OutroEvento("teste")
    barramento.publicar(evento)

    assert falhas[0][0] == evento
    assert falhas[0][1] is falhar
    assert str(falhas[0][2]) == "erro no manipulador"
    assert chamadas == ["depois"]

from dataclasses import dataclass


@dataclass(frozen=True)
class LancamentoRegistrado:
    """Fato de dominio: um lancamento foi registrado."""

    lancamento_id: int

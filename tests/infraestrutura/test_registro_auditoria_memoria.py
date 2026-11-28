from financeiro.infraestrutura.registro_auditoria_memoria import RegistroAuditoriaEmMemoria


def test_entradas_de_auditoria_retorna_copia() -> None:
    auditoria = RegistroAuditoriaEmMemoria()
    auditoria.registrar("LancamentoRegistrado: lancamento 1")

    entradas = auditoria.entradas()
    entradas.clear()

    assert auditoria.entradas() == ["LancamentoRegistrado: lancamento 1"]

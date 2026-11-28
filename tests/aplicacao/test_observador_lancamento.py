from datetime import date
import sqlite3
from collections.abc import Iterator

import pytest

from financeiro.aplicacao.observador_de_lancamento import ObservadorDeLancamento
from financeiro.aplicacao.observadores.alertar_orcamento_excedido import AlertarOrcamentoExcedido
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.dominio.categoria import Categoria
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.orcamento import Orcamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento
from financeiro.infraestrutura.esquema_sqlite import criar_esquema
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.infraestrutura.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite


class ObservadorComFalha(ObservadorDeLancamento):

    def atualizar(self, lancamento: Lancamento) -> None:
        raise RuntimeError("Falha ao verificar reacao")


class ObservadorDeTeste(ObservadorDeLancamento):

    def __init__(self) -> None:
        self.lancamentos: list[Lancamento] = []

    def atualizar(self, lancamento: Lancamento) -> None:
        self.lancamentos.append(lancamento)


def criar_despesa(valor: float, dia: date) -> Lancamento:
    return Lancamento("Compra", valor, dia, Categoria("Moradia", "Despesa"))


@pytest.fixture(params=["memoria", "sqlite"])
def repositorio(request) -> Iterator[RepositorioLancamento]:
    if request.param == "memoria":
        yield RepositorioLancamentoMemoria()
    else:
        conexao = sqlite3.connect(":memory:")
        criar_esquema(conexao)
        repositorio = RepositorioLancamentoSQLite(conexao)
        yield repositorio
        repositorio.fechar()


class TestObservadorDeLancamento:

    def test_alerta_quando_despesa_ultrapassa_orcamento_mensal(
        self,
        repositorio: RepositorioLancamento,
    ) -> None:
        orcamento = Orcamento(Categoria("Moradia", "Despesa"), 100.0)
        observador = AlertarOrcamentoExcedido(repositorio, [orcamento])
        registrar = RegistrarLancamento(repositorio)
        registrar.adicionar_observador(observador)

        registrar.executar(criar_despesa(70.0, date(2026, 8, 1)))
        assert observador.alertas == []
        registrar.executar(criar_despesa(40.0, date(2026, 8, 15)))

        assert len(observador.alertas) == 1
        assert "Moradia" in observador.alertas[0]
        assert "R$ 110.00" in observador.alertas[0]

    def test_observador_nao_recebe_lancamentos_apos_ser_removido(
        self,
        repositorio: RepositorioLancamento,
    ) -> None:
        registrar = RegistrarLancamento(repositorio)
        observador = ObservadorDeTeste()
        registrar.adicionar_observador(observador)
        registrar.remover_observador(observador)

        registrar.executar(criar_despesa(20.0, date(2026, 8, 1)))

        assert observador.lancamentos == []

    def test_lancamento_permanece_registrado_se_observador_falhar(
        self,
        repositorio: RepositorioLancamento,
    ) -> None:
        registrar = RegistrarLancamento(repositorio)
        registrar.adicionar_observador(ObservadorComFalha())
        lancamento = criar_despesa(20.0, date(2026, 8, 1))

        with pytest.raises(RuntimeError, match="Falha ao verificar reacao"):
            registrar.executar(lancamento)

        assert lancamento.id is not None
        assert repositorio.obter(lancamento.id).descricao == "Compra"

from collections.abc import Iterator
from dataclasses import FrozenInstanceError
from datetime import date
import sqlite3

import pytest

from financeiro.aplicacao.manipuladores.alertar_orcamento_excedido import AlertarOrcamentoExcedido
from financeiro.aplicacao.registrar_lancamento import RegistrarLancamento
from financeiro.dominio.categoria import Categoria, CategoriaComposta
from financeiro.dominio.eventos import LancamentoRegistrado
from financeiro.dominio.lancamento import Lancamento
from financeiro.dominio.orcamento import Orcamento
from financeiro.dominio.repositorio_lancamento import RepositorioLancamento
from financeiro.infraestrutura.barramento_em_memoria import BarramentoEmMemoria
from financeiro.infraestrutura.esquema_sqlite import criar_esquema
from financeiro.infraestrutura.repositorio_lancamento_memoria import RepositorioLancamentoMemoria
from financeiro.infraestrutura.repositorio_lancamento_sqlite import RepositorioLancamentoSQLite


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


def criar_despesa(valor: float, dia: date) -> Lancamento:
    return Lancamento("Compra", valor, dia, Categoria("Moradia", "Despesa"))


class TestEventosLancamento:

    def test_evento_de_dominio_e_imutavel(self) -> None:
        evento = LancamentoRegistrado(1)

        with pytest.raises(FrozenInstanceError):
            evento.lancamento_id = 2

    def test_registro_publica_o_evento_depois_de_persistir(
        self,
        repositorio: RepositorioLancamento,
    ) -> None:
        barramento = BarramentoEmMemoria()
        publicados: list[object] = []
        barramento.inscrever(LancamentoRegistrado, publicados.append)
        registrar = RegistrarLancamento(repositorio, barramento)
        lancamento = criar_despesa(20.0, date(2026, 8, 1))

        registrar.executar(lancamento)

        assert len(publicados) == 1
        assert publicados[0] == LancamentoRegistrado(lancamento.id)
        assert repositorio.obter(lancamento.id).descricao == "Compra"

    def test_alerta_de_orcamento_reage_ao_evento(self, repositorio: RepositorioLancamento) -> None:
        barramento = BarramentoEmMemoria()
        observador = AlertarOrcamentoExcedido(
            repositorio,
            [Orcamento(Categoria("Moradia", "Despesa"), 100.0)],
        )
        barramento.inscrever(LancamentoRegistrado, observador)
        registrar = RegistrarLancamento(repositorio, barramento)

        registrar.executar(criar_despesa(70.0, date(2026, 8, 1)))
        assert observador.alertas == []
        registrar.executar(criar_despesa(40.0, date(2026, 8, 15)))

        assert len(observador.alertas) == 1
        assert "Moradia" in observador.alertas[0]
        assert "R$ 110.00" in observador.alertas[0]

    def test_orcamento_de_categoria_composta_soma_categorias_filhas(
        self,
        repositorio: RepositorioLancamento,
    ) -> None:
        barramento = BarramentoEmMemoria()
        categoria_moradia = CategoriaComposta(
            "Moradia",
            "Despesa",
            [Categoria("Aluguel", "Despesa"), Categoria("Condominio", "Despesa")],
        )
        observador = AlertarOrcamentoExcedido(
            repositorio,
            [Orcamento(categoria_moradia, 1000.0)],
        )
        barramento.inscrever(LancamentoRegistrado, observador)
        registrar = RegistrarLancamento(repositorio, barramento)

        registrar.executar(
            Lancamento("Aluguel", 700.0, date(2026, 8, 1), Categoria("Aluguel", "Despesa"))
        )
        registrar.executar(
            Lancamento("Condominio", 400.0, date(2026, 8, 5), Categoria("Condominio", "Despesa"))
        )

        assert len(observador.alertas) == 1
        assert "Moradia" in observador.alertas[0]
        assert "R$ 1100.00" in observador.alertas[0]

    def test_lancamento_permanece_registrado_se_manipulador_falhar(
        self,
        repositorio: RepositorioLancamento,
    ) -> None:
        def manipulador_com_falha(evento: LancamentoRegistrado) -> None:
            raise RuntimeError("Falha ao verificar reacao")

        barramento = BarramentoEmMemoria()
        barramento.inscrever(LancamentoRegistrado, manipulador_com_falha)
        registrar = RegistrarLancamento(repositorio, barramento)
        lancamento = criar_despesa(20.0, date(2026, 8, 1))

        with pytest.raises(RuntimeError, match="Falha ao verificar reacao"):
            registrar.executar(lancamento)

        assert lancamento.id is not None
        assert repositorio.obter(lancamento.id).descricao == "Compra"

from abc import ABC, abstractmethod


class CategoriaFinanceira(ABC):
    """Contrato comum para uma categoria simples ou um grupo de categorias."""

    @property
    @abstractmethod
    def nome(self) -> str:
        pass

    @property
    @abstractmethod
    def tipo(self) -> str:
        pass

    @abstractmethod
    def contem(self, categoria: "Categoria") -> bool:
        pass


class Categoria(CategoriaFinanceira):
    """Categoria simples, usada diretamente pelos lancamentos."""

    def __init__(self, nome: str, tipo: str) -> None:
        tipo_normalizado = tipo.strip().capitalize()
        if tipo_normalizado not in ["Receita", "Despesa"]:
            raise ValueError("Tipo deve ser 'Receita' ou 'Despesa'")

        if not nome.strip():
            raise ValueError("Nome da categoria nao pode ser vazio")

        self._nome = nome.strip()
        self._tipo = tipo_normalizado

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def tipo(self) -> str:
        return self._tipo

    def contem(self, categoria: "Categoria") -> bool:
        return self._nome == categoria.nome and self._tipo == categoria.tipo

    def alterar_nome(self, novo_nome: str) -> None:
        if not novo_nome.strip():
            raise ValueError("Novo nome nao pode ser vazio")
        self._nome = novo_nome.strip()


class CategoriaComposta(CategoriaFinanceira):
    """Grupo que pode conter categorias simples e outros grupos."""

    def __init__(
        self,
        nome: str,
        tipo: str,
        categorias: list[CategoriaFinanceira],
    ) -> None:
        tipo_normalizado = tipo.strip().capitalize()
        if tipo_normalizado not in ["Receita", "Despesa"]:
            raise ValueError("Tipo deve ser 'Receita' ou 'Despesa'")
        if not nome.strip():
            raise ValueError("Nome da categoria nao pode ser vazio")
        if any(categoria.tipo != tipo_normalizado for categoria in categorias):
            raise ValueError("Todas as categorias do grupo devem ter o mesmo tipo")

        self._nome = nome.strip()
        self._tipo = tipo_normalizado
        self._categorias = list(categorias)

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def tipo(self) -> str:
        return self._tipo

    @property
    def categorias(self) -> list[CategoriaFinanceira]:
        return list(self._categorias)

    def contem(self, categoria: Categoria) -> bool:
        return any(item.contem(categoria) for item in self._categorias)

class Categoria:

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

    def alterar_nome(self, novo_nome: str) -> None:
        if not novo_nome.strip():
            raise ValueError("Novo nome nao pode ser vazio")
        self._nome = novo_nome.strip()
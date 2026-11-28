ESQUEMA = """
CREATE TABLE IF NOT EXISTS lancamento (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    descricao TEXT NOT NULL,
    valor REAL NOT NULL,
    data TEXT NOT NULL,
    categoria_nome TEXT NOT NULL,
    categoria_tipo TEXT NOT NULL,
    situacao TEXT NOT NULL DEFAULT 'Pendente'
);
"""


def criar_esquema(conexao) -> None:
    conexao.executescript(ESQUEMA)
    colunas = {
        linha[1]
        for linha in conexao.execute("PRAGMA table_info(lancamento)").fetchall()
    }
    if "situacao" not in colunas:
        with conexao:
            conexao.execute(
                "ALTER TABLE lancamento ADD COLUMN situacao TEXT NOT NULL DEFAULT 'Pendente'"
            )

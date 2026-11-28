from financeiro.infraestrutura.formato_arquivo import FormatoArquivo
from financeiro.infraestrutura.leitor import Leitor, LeitorCSV, LeitorJSON


class CriadorLeitor:
    # Escolhe o leitor de acordo com o formato do arquivo.

    def criar(self, formato: FormatoArquivo) -> Leitor:
        if formato == FormatoArquivo.CSV:
            return LeitorCSV()
        if formato == FormatoArquivo.JSON:
            return LeitorJSON()

        raise ValueError(f"Formato de arquivo desconhecido: {formato}")

from financeiro.infraestrutura.banco_extrato import BancoExtrato
from financeiro.infraestrutura.leitor import ImportadorBancoX, ImportadorBancoY, Leitor


class CriadorImportador:
    # Escolhe o leitor correspondente ao banco de origem do extrato.

    def criar(self, banco: BancoExtrato) -> Leitor:
        if banco == BancoExtrato.BANCO_X:
            return ImportadorBancoX()
        if banco == BancoExtrato.BANCO_Y:
            return ImportadorBancoY()

        raise ValueError(f"Banco de extrato desconhecido: {banco}")

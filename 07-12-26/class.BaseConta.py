class Conta:
    def __init__(self, conta_privada, titular, saldo=0.0):
        self.set_conta_privada(conta_privada)
        self.set_titular(titular)
        self.set_saldo(saldo)

    def get_conta_privada(self):
        return self.__conta_privada

    def get_titular(self):
        return self.__titular

    def get_saldo(self):
        return self.__saldo

    def set_conta_privada(self, conta_privada):
        if isinstance(conta_privada, str) and len(conta_privada) > 0:
            self.__conta_privada = conta_privada
        else:
            print("Erro: Conta inválida.")

    def set_titular(self, titular):
        if isinstance(titular, str) and len(titular) > 0:
            self.__titular = titular
        else:
            print("Erro: Titular inválido.")

    def set_saldo(self, saldo):
        if isinstance(saldo, (int, float)) and saldo >= 0:
            self.__saldo = float(saldo)
        else:
            print("Erro: Saldo inválido.")

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor

    def sacar(self, valor):
        if 0 < valor <= self.__saldo:
            self.__saldo -= valor
        else:
            print("Erro: Saldo insuficiente.")

    def extrato(self):
        print(f"Titular: {self.__titular} | Saldo: {self.__saldo}")


class ContaCorrente(Conta):
    def __init__(self, conta_privada, titular, saldo=0.0, limite=0.0):
        super().__init__(conta_privada, titular, saldo)
        self.set_limite(limite)

    def set_limite(self, limite):
        if isinstance(limite, (int, float)) and limite >= 0:
            self.__limite = float(limite)
        else:
            print("Erro: Limite inválido.")

    def sacar(self, valor):
        if valor > 0 and (self.get_saldo() + self.__limite >= valor):
            self._BaseConta__saldo -= valor
        else:
            print("Erro: Saldo e limite insuficientes.")

    def extrato(self):
        saldo = self.get_saldo()
        limite_disp = self.__limite + saldo if saldo < 0 else self.__limite
        print(f"Titular: {self.get_titular()} | Saldo: {saldo} | Limite: {limite_disp}")


class ContaPoupanca(Conta):
    def __init__(self, conta_privada, titular, saldo=0.0, taxa_rendimento=0.5):
        super().__init__(conta_privada, titular, saldo)
        self.set_taxa_rendimento(taxa_rendimento)

    def set_taxa_rendimento(self, taxa):
        if isinstance(taxa, (int, float)) and 0.1 <= taxa <= 5.0:
            self.__taxa_rendimento = float(taxa)
        else:
            print("Erro: Taxa inválida.")

    def render(self):
        self.depositar(self.get_saldo() * (self.__taxa_rendimento / 100))

    def extrato(self):
        print(f"Titular: {self.get_titular()} | Saldo: {self.get_saldo()} | Taxa: {self.__taxa_rendimento}%")


pp1 = Conta("12345-6", "João Silva", 1000.0)
pp1.extrato()

pp2 = ContaCorrente("98765-4", "Maria Oliveira", 500.0, 1000.0)
pp2.extrato()

pp3 = ContaPoupanca("54321-0", "Carlos Souza", 2000.0, 2.0)
pp3.extrato()
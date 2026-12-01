class ContaBancaria:
    def __init__(self, titular, saldo_inicial):
        self._titular = titular
        self._saldo = 0.0
        self.set_saldo(saldo_inicial) #já usa o  setter

        # -- Getter --
    def get_saldo(self):
            return self._saldo

    def get_titular(self):
            return self._titular

        # -- setter com validção --

    def set_saldo(self,valor):
        if valor >= 0:
           self._saldo = valor
        else:
            print("Saldo não pode ser negativo. Operação ignorada") 

conta = ContaBancaria("Arthur", 700.0)
conta.set_saldo(-100)
print(conta.get_saldo())    
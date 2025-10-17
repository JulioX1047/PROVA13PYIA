class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self._titular = titular
        self._saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
        else:
            print("Valor de depósito inválido.")

    def sacar(self, valor):
        if valor > self._saldo:
            print("Saldo insuficiente para saque.")
        elif valor <= 0:
            print("Valor de saque inválido.")
        else:
            self._saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso.")

    def exibir_saldo(self):
        print(f"Saldo atual de {self._titular}: R$ {self._saldo:.2f}")


# Exemplo de uso
conta = ContaBancaria("João", 1000)
conta.exibir_saldo()
conta.depositar(500)
conta.exibir_saldo()
conta.sacar(300)
conta.exibir_saldo()
conta.sacar(1500)

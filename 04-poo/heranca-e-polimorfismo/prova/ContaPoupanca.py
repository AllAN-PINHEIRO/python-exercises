#Crie uma classe ContaBancaria (pode reaproveitar a lógica do Módulo 4) e uma subclasse ContaPoupanca que sobrescreve o método de depósito para, 
# além de depositar o valor, aplicar automaticamente 1% de rendimento sobre o saldo total logo após o depósito.
from ContaBancaria import ContaBancaria

class ContaPoupanca(ContaBancaria):

    def depositar(self, valor):
        super().depositar(valor)
        self._saldo *= 1.01


contapoupanca1 = ContaPoupanca(20)
contapoupanca1.depositar(100)
print(contapoupanca1.consultar_saldo())



#Classe com lógica de negócio: Crie uma classe ContaBancaria (pode usar como base o exemplo da teoria) com depositar, sacar e consultar_saldo, usando _saldo como atributo protegido por convenção. Teste tentando sacar mais do que o saldo disponível.

class ContaBancaria:


    def __init__(self, saldo_inicial):
        self._saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor

    def sacar(self, valor):
        if valor <= self._saldo:
            self._saldo -= valor
        else:
            print (f"O valor de {valor} não pode ser sacado pois ultrapassa o saldo atual")

    def consultar_saldo(self):
        return self._saldo


#conta1 = ContaBancaria(100)
"""print(conta1.consultar_saldo())
conta1.depositar(20)
print(conta1.consultar_saldo())
conta1.sacar(10)
print(conta1.consultar_saldo())
"""
#conta1.sacar(150)
#try/except básico: Peça um número ao usuário e imprima seu quadrado. Trate o caso de o usuário digitar algo que não seja número, mostrando uma mensagem amigável em vez de deixar o programa quebrar.

class TratamentoBasico:

    def quadrado(self, numero):
        try:
            numero = int(numero)
            return numero*numero
        except TypeError:
            return f"{numero} não é um número valido"

teste1 = TratamentoBasico()
print(teste1.quadrado("a"))

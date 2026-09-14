#Múltiplos except: Escreva uma função dividir(a, b) que recebe dois números via input() e imprime o resultado da divisão. 
# Trate especificamente ValueError (entrada não numérica) e ZeroDivisionError (divisão por zero), cada um com uma mensagem diferente.

class MultiplosExececoes:

    def dividir(self,a,b):
        try:
            return int(a)/int(b)
        except ZeroDivisionError:
            return f"não existe divisão por zero"
        except ValueError:
             return f"{a} ou {b} não é um numero"


teste1 = MultiplosExececoes()

a = input("Insira o primeiro número: ")
b = input("Insira o segundo número: ")


print(teste1.dividir(a,b))
#Recursão — soma: Escreva uma função recursiva soma_ate(n) que soma todos os números de 1 até n (ex: soma_ate(5) = 1+2+3+4+5 = 15). Não use for/while.

def soma(n):
    if n <= 1:
        return n
    return n + soma(n-1)

print(soma(5))


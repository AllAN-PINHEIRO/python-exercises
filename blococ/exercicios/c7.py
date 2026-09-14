#Recursão vs Iteração: Escreva o fatorial(n) das duas formas — uma recursiva, outra com for/while — e confirme que os resultados batem para fatorial(6)

def fatorial(n):
    if n <= 1:
        return 1
    return n * fatorial(n-1)


def fatorial_iterativo(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

print(fatorial(6))  # 720
print(fatorial_iterativo(6))

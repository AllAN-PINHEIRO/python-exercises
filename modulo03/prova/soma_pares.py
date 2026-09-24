#Escreva uma função soma_pares(*numeros) que recebe uma quantidade variável de números e retorna a soma apenas dos valores pares.

def soma_pares(*numeros):
    soma = 0
    for i in numeros:
        if i % 2 == 0:
            soma += i
    return soma

print(soma_pares(2,3,4,1,2,6,2,3,3))
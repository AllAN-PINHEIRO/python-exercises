#Recursão — contagem regressiva: Escreva uma função recursiva contagem_regressiva(n) que imprime de n até 1 e depois "Fogo!" (mesmo resultado do exercício do Módulo 1, mas agora sem while).

def contagem_regressiva(n):
    print(n)
    if n >1:
        contagem_regressiva(n-1)
    else:
        print("Fogo!")

contagem_regressiva(5)
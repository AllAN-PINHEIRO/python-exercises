#Escreva um programa que peça 5 notas de um aluno (uma por vez, com input), calcule a média e diga se ele foi aprovado (média >= 6).

def media_notas(lista):
    soma = 0
    for i in lista:
        soma += i

    aprovado = "aprovado"
    media = soma/len(lista)
    if media <6:
        aprovado = "reprovado"

    return aprovado


def adicionar_notas():
    lista = []
    while len(lista) < 5:
        nota = int(input("insira as notas uma a uma: "))
        lista.append(nota)
    return media_notas(lista)

    """
    alternativamente podemos usar apenas input
    nota1 = input("insira sua nota )
    nota2 = input("insira sua nota )
    nota3 = input("insira sua nota )
    nota4 = input("insira sua nota )
    nota5 = input("insira sua nota )
    """


print(adicionar_notas())
    
        
    

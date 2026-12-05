#Contador de palavras: Peça um texto ao usuário (input()), e usando .split() e um dicionário, conte quantas vezes cada palavra aparece — igual ao exemplo da teoria, mas você escreve do zero.

texto = input()
dicionario_de_apalavras = {}
lista = texto.strip().split(" ")
for i in lista :
    if i in dicionario_de_apalavras:
        dicionario_de_apalavras[i] += 1
    else:
        dicionario_de_apalavras [i] = 1 

print(dicionario_de_apalavras)




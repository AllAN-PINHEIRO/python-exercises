#Maior de uma lista: Dada a lista numeros = [4, 8, 15, 16, 23, 42], encontre e imprima o maior valor sem usar a função max() (o objetivo é treinar a lógica de comparação).

lista = [4, 8, 15, 16, 23, 42]

maior_numero = lista[0]
for i in lista:
    
    if maior_numero < i:
        maior_numero = i

print(maior_numero)
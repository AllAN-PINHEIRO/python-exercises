#Escreva uma função remover_duplicados(lista) que recebe uma lista e retorna uma nova lista sem valores repetidos, 
# mantendo a ordem original (atenção: só usar set() direto perde a ordem — pense em como resolver com um for e um set auxiliar para checagem).


def remover_duplicados(lista):
    vistos = set()
    nova_lista = []
    for item in lista:
        if item not in vistos:
            vistos.add(item)
            nova_lista.append(item)
    return nova_lista

lista = [2,2,1,56,66,56,3,4,1,34,4]
print (remover_duplicados(lista))

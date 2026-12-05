#Escreva uma função tem_repetido(lista) que retorna True se algum valor aparece mais de uma vez na lista, False caso contrário. 
#Use um set para a checagem (não use .count() nem compare a lista com ela mesma). Teste com [1, 2, 3, 4] (deve dar False) e [1, 2, 3, 2] (deve dar True).


def tem_repetido(lista):
    vistos = set()
    for item in lista:
        if item in vistos:
            return True
        vistos.add(item)
    return False

print(tem_repetido([1, 2, 3, 4])) 
print(tem_repetido([1, 2, 3, 2]))  
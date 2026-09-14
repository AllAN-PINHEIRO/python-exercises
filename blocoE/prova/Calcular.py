#Escreva uma função calcular_media(notas) que recebe uma lista de notas e retorna a média — 
# mas lança um ValueError com uma mensagem clara se a lista estiver vazia (evitando a divisão por zero que aconteceria naturalmente). 
# Teste os dois cenários (lista com notas, lista vazia) usando try/except

class Calcular:
    pass

def calcular_media(notas):
    if not notas:
       raise ValueError (f"lista está vazia")
   
    soma = 0
    for nota in notas:
        soma += nota
    return soma / len(notas)
       
    

try:
    print(calcular_media([]))
except ValueError as erro:
    print(erro)


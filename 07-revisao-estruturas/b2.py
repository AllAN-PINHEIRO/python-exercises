#Remover duplicados mantendo a lógica: Dada numeros = [1, 3, 3, 5, 5, 5, 7], 
#use um set para descobrir quantos valores únicos existem, sem usar len(set(numeros)) diretamente — primeiro converta, guarde numa variável, depois calcule o tamanho.


numeros = [1, 3, 3, 5, 5, 5, 7]

unico = set(numeros)
valores_unicos = 0
for i in unico:
    valores_unicos+= 1

print(f"existem {valores_unicos} na lista")
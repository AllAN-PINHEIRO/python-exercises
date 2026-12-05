#Tabuada: Peça um número e imprima a tabuada dele de 1 a 10, usando for

numero = int(input("numero: "))

for i in range(1,11):
    print(f"{numero} x {i} = {numero*i}")
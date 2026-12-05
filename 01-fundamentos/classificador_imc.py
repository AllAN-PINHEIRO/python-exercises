#Classificador de IMC: Peça peso e altura, calcule o IMC (peso / altura**2) e diga a classificação (abaixo do peso, normal, sobrepeso, obesidade) usando if/elif/else.

peso_usuario = float(input("insira seu peso: "))
altura_usuario = float(input("insira sua altura: "))
imc = (peso_usuario / altura_usuario**2)

if imc < 18.5:
    print(" abaixo do peso")
elif imc >= 18.5 and imc < 24.9:
    print("saudavel")
elif imc >= 25.0 and imc < 29.9:
    print ("sobrepeso")
else:
    print("obesidade")
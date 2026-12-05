#Escreva um programa que inverta uma string sem usar [::-1] nem funções prontas (use um for ou while e vá construindo o resultado).


texto = input("Digite uma texto para inverter: ")
texto_invertido = ""

for caractere in texto:
    # Adiciona o caractere atual na FRENTE do resultado acumulado
    texto_invertido = caractere + texto_invertido
    #s -> n=s -> i+ns
    
print(f"Resultado: {texto_invertido}")
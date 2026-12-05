#Menu simples (desafio, integra tudo): Crie um programa com while True que mostra um menu:



def somar_numeros():
    numero1 = float(input("numero: "))
    numero2 = float(input("outro numero: "))
    print(numero1+numero2)

def numero_primo():
    numero = int(input("digite um número: "))
    if numero <= 1:
            print("Seu número precisa ser maior que 1")
            return
    primo = True
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break  

    if primo:
        print("Seu número é primo")
    else:
        print("Seu número não é primo")           



def menu():
    while True:
        opcao = input(" 1- Somar dois números \n 2- Verificar se um número é primo \n Sair \n")
        if opcao == "1":
            somar_numeros()
        elif opcao == "2":
            numero_primo()
        elif opcao == "3":
            break

menu()
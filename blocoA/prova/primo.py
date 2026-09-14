#Escreva uma função eh_primo(numero) que retorna True ou False.

def eh_primo(numero):
    if numero <= 1:
        return False

    primo = True
    for i in range(2,numero):
        if numero % i == 0:
            primo = False
            break
    return primo


print(eh_primo(5))
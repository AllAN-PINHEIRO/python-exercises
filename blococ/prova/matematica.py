#Crie dois arquivos: matematica.py com uma função eh_primo(numero), e main.py que importa essa função e a usa para imprimir todos os números primos entre 1 e 50.

def eh_primo(numero):
    if numero <= 1:
        return False
    for i in range(2, numero):
        if numero % i == 0:
            return False
    return True
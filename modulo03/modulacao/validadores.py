def senha_forte(senha):
    lista_senha = list(senha)
    if len(lista_senha) >= 8:
        validado = False
        for i in (lista_senha):
            if i.isnumeric():
                validado =True
        return validado
    else:
        print("precisa ter 8 digitos ou mais ")
        return False

def numero_primo(numero):
    if numero <= 1:
            return False
    primo = True
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break  

    if primo:
       return True
    else:
        return False        


def eh_palindromo(palavra):
    palavra_tratada = palavra.lower().replace(" ", "")

    palavra_invertida =  palavra_tratada[::-1]
    if palavra_invertida == palavra_tratada:
        return True, palavra_invertida
    else:
        return False, palavra_invertida

if __name__ == "__main__":
    print(senha_forte("213123qwedwqd"))
    print(eh_palindromo("Arara"))
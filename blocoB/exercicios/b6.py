#Palíndromo: Escreva uma função eh_palindromo(palavra) que retorna True se a palavra é igual a ela mesma invertida (ex: "arara", "ovo").
#Ignore maiúsculas/minúsculas e espaços (use .lower() e .replace(" ", "")).



def eh_palindromo(palavra):
    palavra_tratada = palavra.lower().replace(" ", "")

    palavra_invertida =  palavra_tratada[::-1]
    if palavra_invertida == palavra_tratada:
        return True
    else:
        return False

print(eh_palindromo("Arara"))

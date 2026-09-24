#Testes com assert: Escreva 3 funções simples (podem ser reaproveitadas de módulos anteriores: eh_primo, eh_palindromo, fatorial) e, para cada uma, 
# escreva pelo menos 3 asserts testando casos diferentes — incluindo pelo menos um caso de borda (como eh_primo(1), eh_palindromo(""), fatorial(0)).

def eh_primo(numero):
    if numero <= 1:
        return False

    primo = True
    for i in range(2,numero):
        if numero % i == 0:
            primo = False
            break
    return primo

def eh_palindromo(palavra):
    palavra_tratada = palavra.lower().replace(" ", "")

    palavra_invertida =  palavra_tratada[::-1]
    if palavra_invertida == palavra_tratada:
        return True
    else:
        return False

def fatorial(n):
    if n <= 1:
        return 1
    return n * fatorial(n-1)


assert eh_primo(1) == False
assert eh_primo(2) == True
assert eh_primo(9) == False   # caso adicional: número ímpar não-primo

assert eh_palindromo("arara") == True
assert eh_palindromo("banana") == False
assert eh_palindromo("") == True   # string vazia é palíndromo por definição — caso de borda real

assert fatorial(0) == 1
assert fatorial(1) == 1
assert fatorial(5) == 120
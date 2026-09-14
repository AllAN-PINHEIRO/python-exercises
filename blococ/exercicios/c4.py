#Escopo: Escreva um pequeno programa que demonstre (com prints) a diferença entre uma variável local e uma global — sem usar global, resolvendo com parâmetro + retorno.
x =2
def demonstracao():
    x = 0
    return x

print(f" essa é a varavel x global {x} \n e esta é a varivael x local {demonstracao()}")
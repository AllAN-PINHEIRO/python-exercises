#Escreva uma função contar_vogais(texto) que retorna quantas vogais existem em um texto (use um dicionário para contar cada vogal separadamente, não só o total).



def contarVogais(texto):
    texto_tratado = texto.lower().strip(" ")
    contagem_vogais = {}
    letras_separadas = list(texto_tratado)
    vogais = ["a","e","i","o","u"]
    for i in letras_separadas:
        if i in vogais:
            if i in contagem_vogais:
                contagem_vogais[i] +=1
            else:
                contagem_vogais[i] = 1

        else: 
            continue
    return contagem_vogais


print(contarVogais("texto em cima da mesa"))
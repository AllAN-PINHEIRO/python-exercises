#**kwargs na prática: Crie montar_ficha(**info) que recebe dados de um funcionário (nome, cargo, salário, etc — quantidade variável) e imprime tudo formatado, um por linha.

def montar_ficha(**info):
    for chave, valor in info.items():
        print(chave,valor)


montar_ficha(nome= "Allan", funcao ="Dev junior", salario= 2000, tempo = "novo contratado")
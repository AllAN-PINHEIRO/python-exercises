#Lista de compras: Crie uma lista vazia. Em loop, peça itens ao usuário até ele digitar "sair". Ao final, imprima a lista completa e quantos itens foram adicionados (len()).


lista = []

def adicionar_lista():
    while True :
        novo_item = input("digite para adicionar um novo item ou digite sair para encerrar ")
        if novo_item != "sair":
            lista.append(novo_item)
        else:
            print(F"Lista: {lista} \n Foram adicionados {len(lista)} itens")
            break


adicionar_lista()

#Função com padrão: Crie criar_pedido(item, quantidade=1) que imprime "Pedido: {quantidade}x {item}". Chame uma vez só com item, outra vez com item e quantidade.


def criar_pedido(item, quantidade=1):
    print (f"Pedido: {quantidade} x {item}")

criar_pedido("almondegas")
criar_pedido("pasteis", 4)

#Desafio (integra tudo): Crie um "cadastro de produtos" onde cada produto é um dicionário com nome, preco e quantidade, todos guardados numa lista de dicionários. Exemplo de item: {"nome": "Mouse", "preco": 59.9, "quantidade": 3}. 
# Faça um menu que permita: adicionar produto, listar todos (formatando o preço com :.2f), e calcular o valor total do estoque (soma de preco * quantidade de todos os produtos).


produtos = [
    {
        "nome": "Notebook",
        "preco": 3500.00,
        "quantidade": 5
    },
    {
        "nome": "Mouse sem fio",
        "preco": 89.90,
        "quantidade": 15
    }
]

def adicionarProduto():
    nomeProduto = input("nome do produto: ")
    precoProduto = float (input("insira o preço do produto: "))
    quantidadeProduto = float (input("insira a quantidade do produto: "))
    dadosProduto = {}
    dadosProduto.update({"nome": nomeProduto,
                         "preco": precoProduto,
                         "quantidade": quantidadeProduto})
    produtos.append(dadosProduto)

def listar_produtos():
    for i in produtos:
        for chave, valor in i.items():
            print(f"{chave}: {valor}")
        print(4*"-")

def relaotrioEstoque():
    total = 0
    for produto in produtos:
        total += produto["preco"] * produto["quantidade"]
    return total


def menu():
    while True:

        opcao = input(" 1- Adicionar produto \n 2-Listar Produtos \n 3- total de valor em estoque\n")
        if opcao == "1":
          adicionarProduto()
        elif opcao == "2":
            listar_produtos()
        elif opcao =="3":
            print(f"total em estoque de {relaotrioEstoque()}")
        else:
            print("programa encerrado")
            break

menu()
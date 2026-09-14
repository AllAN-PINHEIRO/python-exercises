#Classe Produto (retomando o Módulo 2): Crie uma classe Produto com nome, preco, quantidade, e métodos valor_total_em_estoque() e repor_estoque(quantidade). 
# Crie uma lista de 3 objetos Produto diferentes e, usando um for, calcule a soma do valor total de todos eles.

class Produto:

    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def valor_total_em_estoque(self):
        return self.preco * self.quantidade

    def repor_estoque(self, quantidade_adicional):
        if quantidade_adicional > 0:
            self.quantidade += quantidade_adicional

    def __str__(self):
        return self.nome


"""produto1 = Produto("mouse", 23.99, 20)
produto2 = Produto("teclado", 35.00, 10)
produto3 = Produto("monitor", 800.00, 30)

lista = [produto1,produto2,produto3]
valor_total = 0
for i in lista:
    valor_total += i.preco*i.quantidade

print(valor_total)
"""


#Desafio (integra tudo): Crie uma classe CarrinhoDeCompras que guarda uma lista de objetos Produto internamente (não uma lista de dicionários). 
# Métodos: adicionar_produto(produto), remover_produto(nome) (remove pelo nome), valor_total() (soma o valor de todos os produtos do carrinho, considerando quantidade de cada um),
# e __str__ (lista os produtos do carrinho de forma legível).


class carrinho_de_compra:

    def __init__(self):
        self.lista = []

    def adicionar_produto(self):
        
        nome = input("nome do produto: ")
        preco = float(input ("preco: "))
        quantidade = int(input("quantidade: "))

        produto = Produto(nome,preco,quantidade)
        self.lista.append(produto)

    def remover_produto(self,nome):
        for i in self.lista:
            if i.nome == nome:
                self.lista.remove(i)
                break


    def soma_valor_carrinho(self):
        valor_total = 0
        for i in self.lista:
            valor_total += i.preco*i.quantidade

        return valor_total
    def __str__(self):
        itens_formatados = [
        f"{produto.nome} {produto.preco} {produto.quantidade}" for produto in self.lista
        ]
        return ",".join(itens_formatados)
        

"""carrinho = carrinho_de_compra()
carrinho.adicionar_produto()
carrinho.adicionar_produto()

carrinho.remover_produto("a")
valorcompra = carrinho.soma_valor_carrinho()

if valorcompra > 1000:
    valorcompra *= 0.90
    print("desconto aplicado automaticamente")"""
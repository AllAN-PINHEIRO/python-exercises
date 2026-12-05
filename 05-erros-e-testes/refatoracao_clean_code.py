#Refatoração para Clean Code: Pegue uma das suas próprias funções de módulos anteriores que originalmente misturava cálculo com print (por exemplo, o soma_valor_carrinho que você escreveu no Módulo 4) e 
# reescreva aplicando o princípio de responsabilidade única — a função só calcula e retorna; um trecho separado decide o que fazer com o resultado (imprimir, comparar, etc.).
class carrinho_de_compra:
    def soma_valor_carrinho(self):
        valor_total = 0
        for i in self.lista:
            valor_total += i.preco*i.quantidade

        return valor_total


carrinho = carrinho_de_compra()
carrinho.adicionar_produto()
carrinho.adicionar_produto()

carrinho.remover_produto("a")
valorcompra = carrinho.soma_valor_carrinho()

if valorcompra > 1000:
    valorcompra *= 0.90
    print("desconto de 10zão aplicado automaticamente")

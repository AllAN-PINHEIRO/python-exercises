#Lista de objetos em JSON: Reaproveitando a classe Produto do Módulo 4, crie 3 produtos, converta cada um para dicionário 
# (dica: você pode usar produto.__dict__ para converter um objeto em dicionário automaticamente, ou escrever um método próprio) e salve a lista inteira como produtos.json.
import sys
import os

caminho_a1 = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(caminho_a1)
from blocoD.exercicio4.Produto import Produto
import json

class arquivoJson():

    @staticmethod
    def convertendo_produto(lista_produto):
        return [produto.__dict__ for produto in lista_produto]

    @staticmethod
    def salvando_produto(produtos, caminho="produtos.json"):
        with open (caminho, "w") as arquivo:
            json.dump(produtos, arquivo, indent=4)


produto1 = Produto("mouse", 23.99, 20)
produto2 = Produto("teclado", 35.00, 10)
produto3 = Produto("monitor", 800.00, 30)
lista_produtos = [produto1,produto2,produto3]
produto_dicionario1 = arquivoJson.convertendo_produto(lista_produtos)
arquivoJson.salvando_produto(produto_dicionario1)
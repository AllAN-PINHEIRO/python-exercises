#Integração com Python (desafio): Escreva um pequeno sistema em Python (usando sqlite3) que simula um cadastro de clientes: funções adicionar_cliente(nome, email), 
# buscar_cliente_por_email(email), listar_clientes(), todas interagindo com o banco através de SQL parametrizado (sempre usando ?, nunca f-string).

from bd import banco_dados

class Cadastro:

    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
        self._banco = banco_dados()


    def adicionar_cliente(self):
        self._banco.insere_dados(self.nome, self.email)

    def buscar_cliente(self):
        return self._banco.consultar_cadastro(self.email)

    def listar_clientes(self):
        return self._banco.listar_clientes()


"""cliente2 = Cadastro("allan", "allan@allan")
cliente2.adicionar_cliente()"""



banco = banco_dados()
todos_clientes = banco.listar_clientes()
for cliente in todos_clientes:
    print(cliente)



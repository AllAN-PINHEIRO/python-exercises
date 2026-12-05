#Integração com Python (desafio): Escreva um pequeno sistema em Python (usando sqlite3) que simula um cadastro de clientes: funções adicionar_cliente(nome, email), 
# buscar_cliente_por_email(email), listar_clientes(), todas interagindo com o banco através de SQL parametrizado (sempre usando ?, nunca f-string).

import sqlite3



class banco_dados:

    def __init__(self):
        self.conexao = sqlite3.connect("cadastro_clientes.db")
        self.cursor = self.conexao.cursor()
        self.criando_banco()

    def criando_banco(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS cadastros (
            id integer primary key,
            nome varchar(25) not null,
            email varchar(45) not null
            )        
        """)
        self.conexao.commit()

    def insere_dados(self,nome, email):
        self.cursor.execute("INSERT INTO cadastros(nome,email) VALUES(?,?)", (nome, email))
        self.conexao.commit()

    def consultar_cadastro(self, email):
        self.cursor.execute("SELECT nome,email FROM cadastros WHERE email = ?", (email,))
        resultado = self.cursor.fetchone()
        return resultado
        

    def listar_clientes(self):
        self.cursor.execute("SELECT id, nome, email FROM cadastros")
        return self.cursor.fetchall()
        
        




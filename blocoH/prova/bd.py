#Crie duas tabelas relacionadas, autores (id, nome) e livros (id, titulo, autor_id). Insira 3 autores e pelo menos 5 livros distribuídos entre eles. Escreva um JOIN que liste todos os livros com o nome do autor correspondente.

import sqlite3

class banco_dados:

    def __init__(self):
        self.conexao = sqlite3.connect("biblioteca.db")
        self.cursor = self.conexao.cursor()
        self.cursor.execute("PRAGMA foreign_keys = ON")

        self.cria_tabela_autores()
        self.cria_tabela_livros()
        

    def cria_tabela_autores(self):
        self.cursor.execute(""" CREATE TABLE IF NOT EXISTS autores(
                id INTEGER PRIMARY KEY,
                nome VARCHAR(25)
                ) 
            """)

    def cria_tabela_livros(self):
        self.cursor.execute(""" CREATE TABLE IF NOT EXISTS livros(
            id INTEGER PRIMARY KEY,
            titulo VACHAR(45),
            autor_id INTEGER,
            FOREIGN KEY (autor_id) REFERENCES autores (id)
            )""")


    def inserir_dados(self):
        
        autores = [
            ('Machado de Assis',),
            ('J.K. Rowling',),
            ('J.R.R. Tolkien',)
        ]
        self.cursor.executemany("INSERT INTO autores (nome) VALUES (?)", autores)


        livros = [
            ('Dom Casmurro', 1),
            ('Memórias Póstumas de Brás Cubas', 1),
            ('Harry Potter e a Pedra Filosofal', 2),
            ('O Senhor dos Anéis: A Sociedade do Anel', 3),
            ('O Hobbit', 3)
        ]
        self.cursor.executemany("INSERT INTO livros (titulo, autor_id) VALUES (?, ?)", livros)
        
        self.conexao.commit()

    def lista_livros_autor(self):
        self.cursor.execute("SELECT a.nome, l.titulo from autores a join livros l ON a.id = l.autor_id")
        return self.cursor.fetchall()

#Usando a mesma estrutura, escreva uma consulta com GROUP BY que mostre quantos livros cada autor tem.

    def livros_autor(self):
        self.cursor.execute("SELECT a.nome, COUNT(*) FROM livros l join autores a ON l.autor_id = a.id  GROUP BY l.autor_id ")
        return self.cursor.fetchall()


#Escreva uma função Python buscar_livros_por_autor(nome_autor) que recebe o nome de um autor e retorna todos os livros dele, usando SQL parametrizado (nunca f-string direta na query).

    def buscar_livros_por_autor(self, autor):
        self.cursor.execute("SELECT l.titulo FROM livros l JOIN autores a ON l.autor_id = a.id WHERE a.nome = ?", (autor,))
        return self.cursor.fetchall()


banco = banco_dados()

#dados já inseridos
#banco.inserir_dados()

#print(banco.lista_livros_autor())
#print(banco.livros_autor())
print(banco.buscar_livros_por_autor("J.R.R. Tolkien"))



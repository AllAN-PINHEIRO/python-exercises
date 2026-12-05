import sqlite3

#Criando e populando uma tabela: Crie uma tabela alunos com id, nome, idade e curso. Insira pelo menos 5 alunos diferentes usando INSERT, com placeholders (nunca com f-string direta).

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS alunos (
        id INTEGER  PRIMARY KEY,
        nome VARCHAR(25) NOT NULL,
        idade INT NOT NULL,
        curso VARCHAR(25) NOT NULL
    )
""")

cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Allan", 25,"ADS"))
cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Sanji", 23,"culinaria"))
cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Ging", 33,"arqueologo"))
cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Goku", 35,"Educação fisica"))
cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Gohan", 25,"Ciencias"))
conexao.commit()


cursor.execute("SELECT * FROM alunos")
resultado = cursor.fetchall()
for linhas in resultado:
    print(linhas)



cursor.close()


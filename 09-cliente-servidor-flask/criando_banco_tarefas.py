import sqlite3

conexao = sqlite3.connect("banco_tarefas.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tarefas(
    id INTEGER PRIMARY KEY,
    descricao VARCHAR(45)    )""")

tarefa = "teste"
cursor.execute("INSERT INTO tarefas (descricao) VALUES (?)", (tarefa,))
conexao.commit()

cursor.execute("SELECT * FROM  tarefas")
resultado = cursor.fetchall()
print(resultado)


#Duas tabelas relacionadas: Crie uma tabela matriculas com id, aluno_id (chave estrangeira referenciando alunos), e disciplina. Insira algumas matrículas. Escreva um JOIN que mostre o nome do aluno junto com a disciplina em que está matriculado.

import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS matriculas(
        id INTEGER PRIMARY KEY,
        id_aluno INTEGER,
        disciplina VARCHAR(25),
        FOREIGN KEY (id_aluno) REFERENCES alunos(id)
    )
""")

cursor.execute("INSERT INTO matriculas (id_aluno, disciplina) VALUES (1, 'Lógica de Programação')")
cursor.execute("INSERT INTO matriculas (id_aluno, disciplina) VALUES (1, 'Banco de Dados')")
cursor.execute("INSERT INTO matriculas (id_aluno, disciplina) VALUES (2, 'culinaria estrangeira')")
cursor.execute("INSERT INTO matriculas (id_aluno, disciplina) VALUES (3, 'historia I')")
conexao.commit()


cursor.execute("select m.disciplina, a.nome from matriculas m join alunos a ON m.id_aluno = a.id ")
resultado= cursor.fetchall()
print(resultado)
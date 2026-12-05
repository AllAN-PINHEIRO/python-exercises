#Atualizando e removendo: Atualize o curso de um aluno específico (usando WHERE pelo id, nunca por outro critério que possa ter ambiguidade). Remova um aluno específico. Confirme com um SELECT * antes e depois de cada operação.

import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute("UPDATE alunos SET curso = 'Mestrado Artes Marciais' WHERE id = 4 ")
conexao.commit()

cursor.execute("select * from alunos")
resultados = cursor.fetchall()
for linha in resultados:
    print(linha)


cursor.execute("delete from alunos where id = 1")
conexao.commit()

cursor.execute("select * from alunos")
resultados = cursor.fetchall()
for linha in resultados:
    print(linha)


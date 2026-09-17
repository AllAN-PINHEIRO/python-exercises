#Agregação: Usando a tabela de alunos, escreva consultas com COUNT, AVG (média de idade) e GROUP BY curso (quantos alunos por curso).

import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute("select count(*) from alunos")
resultado = cursor.fetchall()
print(resultado)


cursor.execute("select avg(idade) from alunos")
resultado = cursor.fetchall()
print(resultado)


cursor.execute("select curso, count(*) from alunos group by curso")
resultado = cursor.fetchall()
print(resultado)
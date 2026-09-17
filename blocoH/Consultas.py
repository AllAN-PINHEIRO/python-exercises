#Consultas com filtro: Escreva consultas SELECT para: todos os alunos de um curso específico; alunos com idade maior que 20; os 3 alunos mais novos (ORDER BY + LIMIT).

import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()


cursor.execute("SELECT * FROM alunos WHERE curso = 'ADS' ")
resultados = cursor.fetchall()
for linhas in resultados:
    print(linhas)

print("-"*10)

cursor.execute("SELECT * FROM alunos WHERE idade > 20")
resultados = cursor.fetchall()
for linha in resultados:
    print(linha)
print("-"*10)

cursor.execute("SELECT * FROM alunos ORDER BY idade LIMIT 3")
resultados = cursor.fetchall()
for linha in resultados:
    print(linha)

cursor.close()
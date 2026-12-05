#Interseção de listas: Dadas duas listas de nomes de alunos matriculados em duas disciplinas diferentes, 
# descubra quais alunos estão matriculados nas duas (dica: use set e o operador &).

alunos_matematica = ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Fábio"]
alunos_fisica = ["Carla", "Diego", "Gustavo", "Helena", "Elisa"]


intersecao = set(alunos_matematica) & set(alunos_fisica)
print(intersecao)
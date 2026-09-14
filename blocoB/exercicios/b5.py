#Notas de alunos (combinando estruturas): Crie um dicionário onde a chave é o nome do aluno e o valor é uma lista de notas. 
# Ex: {"Allan": [8, 7, 9]}. Peça 3 alunos com 3 notas cada, depois imprima a média de cada um.


adicionario_aluno = {}


def adicionar_aluno():
    nome_aluno = input("nome aluno: ")
    notas_aluno = []
    while len(notas_aluno) < 3:
        notas_aluno.append(int(input("nota: ")))

    adicionario_aluno[nome_aluno] = notas_aluno

def media():
    
    for chave, valor in adicionario_aluno.items():
        soma = 0
        for i in valor:
            soma += i
        media = soma/len(valor)
        print(f"aluno {chave}, media {media}")
        



def menu():
    while True:
        opcao = input(" 1-Adcionar alune e nota \n 2- media \n 3- encerrar")
        if opcao == "1":
            adicionar_aluno()
        elif opcao == "2":
            media()
        elif opcao == "3":
            break

menu()
#Agenda de contatos (dicionário): Crie um dicionário vazio agenda = {}. 
# Faça um menu com opções: adicionar contato (nome: telefone), buscar contato por nome (use .get() com valor padrão "não encontrado"), listar todos os contatos, sair.

agenda ={}

def adicionar_contato():
    nome = input("nome do contato: ")
    telefone = input("numero do contato")
    agenda[nome] = telefone

def buscar_contato():
    nome = input("buscar contato: ")
    print(agenda.get(nome,"contato não encontrato"))

def lista_contatos():
    for chave, valor in agenda.items():
        print(f"{chave}: {valor}")

def menu():
    while True:
        opcao = input(" 1- adicione um contato \n 2-buscar contato \n 3-Listar todos os contatos \n 4-Sair\n")
        if opcao == "1":
            adicionar_contato()
        elif opcao == "2":
            buscar_contato()
        elif opcao == "3":
            lista_contatos()
        elif opcao == "4":
            print("processo encerrado...")
            break
        else:
            print("opção invalida")

menu()
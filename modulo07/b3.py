#self.agenda de contatos (dicionário): Crie um dicionário vazio self.agenda = {}. 
# Faça um menu com opções: adicionar contato (nome: telefone), buscar contato por nome (use .get() com valor padrão "não encontrado"), listar todos os contatos, sair.


class dicionario:

    def __init__(self):
        self.agenda = {}

    def adicionar_contato(self):
        nome = input("nome do contato: ")
        telefone = input("numero do contato")
        self.agenda[nome] = telefone

    def buscar_contato(self):
        nome = input("buscar contato: ")
        print(self.agenda.get(nome,"contato não encontrato"))

    def lista_contatos(self):
        for chave, valor in self.agenda.items():
            print(f"{chave}: {valor}")

    def menu(self):
        while True:
            opcao = input(" 1- adicione um contato \n 2-buscar contato \n 3-Listar todos os contatos \n 4-Sair\n")
            if opcao == "1":
                self.adicionar_contato()
            elif opcao == "2":
                self.buscar_contato()
            elif opcao == "3":
                self.lista_contatos()
            elif opcao == "4":
                print("processo encerrado...")
                break
            else:
                print("opção invalida. necessário informar um numero valido!!")


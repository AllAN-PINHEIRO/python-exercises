from Gerente import Gerente
from Vendedor import Vendedor
from Estagiario import Estagiario

class salariosFuncionario:
    def __init__(self):
        self.Lista_salarios = []


    def inclui_funcionario(self, funcionario):
        self.Lista_salarios.append(funcionario)


    def imprimir_salarios(self):
        for funcionario in self.Lista_salarios:
            print(funcionario.calcular_salario())

lista = salariosFuncionario()
gerente1 = Gerente("algusto")
Vendedor1 = Vendedor("pedro", 200)
estagiario1 = Estagiario("João")

lista.inclui_funcionario(gerente1)
lista.inclui_funcionario(Vendedor1)
lista.inclui_funcionario(estagiario1)

lista.imprimir_salarios()



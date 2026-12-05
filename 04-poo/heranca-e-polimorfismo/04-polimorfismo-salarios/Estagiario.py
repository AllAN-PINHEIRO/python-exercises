from Funcionario import Funcionario

# Crie três subclasses: Vendedor (salário base + comissão, que é um atributo próprio dele), Gerente (salário base + bônus fixo) e Estagiario (recebe só uma bolsa fixa, ignorando o salario_base). 

class Estagiario(Funcionario):

    def __init__(self, nome):
        super().__init__(nome)
        self.bolsa = 800

    def calcular_salario(self):
        return self.bolsa


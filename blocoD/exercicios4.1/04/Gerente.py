from Funcionario import Funcionario
# Crie três subclasses: Vendedor (salário base + comissão, que é um atributo próprio dele), Gerente (salário base + bônus fixo) e Estagiario (recebe só uma bolsa fixa, ignorando o salario_base). 

class Gerente(Funcionario):

    def __init__(self, nome):
        super().__init__(nome)
        self.bonus_fixo = 500

    def calcular_salario(self):
        return self.salario_base + self.bonus_fixo


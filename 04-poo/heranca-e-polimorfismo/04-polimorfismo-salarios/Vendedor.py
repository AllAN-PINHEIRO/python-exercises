from Funcionario import Funcionario

# Crie três subclasses: Vendedor (salário base + comissão, que é um atributo próprio dele), Gerente (salário base + bônus fixo) e Estagiario (recebe só uma bolsa fixa, ignorando o salario_base). 

class Vendedor(Funcionario):
    def __init__(self, nome, comissao):
        super().__init__(nome)
        self.comissao = comissao

    def calcular_salario(self):
        return self.salario_base + self.comissao



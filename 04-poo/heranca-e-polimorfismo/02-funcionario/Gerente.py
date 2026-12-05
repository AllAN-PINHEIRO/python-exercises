from Funcionario import Funcionario

#Crie uma subclasse Gerente que sobrescreve calcular_salario() para retornar salario_base + 1000 (um bônus fixo de gerência).
class Gerente(Funcionario):

    def calcular_salario(self):
        return self.salario_base + 1000




gerente = Gerente("maria",2000)
print(gerente.calcular_salario())
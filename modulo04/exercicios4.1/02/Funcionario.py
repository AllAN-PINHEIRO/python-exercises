#Herança com lógica própria: Crie uma classe Funcionario com nome e salario_base, e um método calcular_salario() que simplesmente retorna salario_base. 
# Crie uma subclasse Gerente que sobrescreve calcular_salario() para retornar salario_base + 1000 (um bônus fixo de gerência).

class Funcionario:

    def __init__(self, nome,salario_base):
        self.nome = nome
        self.salario_base = salario_base


    def calcular_salario(self):
        return self.salario_base


#Desafio (integra tudo): Crie uma classe abstrata Funcionario com atributos nome e salario_base, e um método abstrato calcular_salario(). 
# Crie três subclasses: Vendedor (salário base + comissão, que é um atributo próprio dele), Gerente (salário base + bônus fixo) e Estagiario (recebe só uma bolsa fixa, ignorando o salario_base). 
# Crie uma lista com um objeto de cada tipo e, usando um único for (polimorfismo), imprima o salário calculado de cada um.
from abc import ABC, abstractmethod

class Funcionario(ABC):

  
    def __init__(self, nome):
        self.nome = nome
        self.salario_base = 1800.00

    @abstractmethod
    def calcular_salario(self):
        pass
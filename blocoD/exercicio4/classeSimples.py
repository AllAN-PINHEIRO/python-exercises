#Classe simples: Crie uma classe Pessoa com __init__ recebendo nome e idade. Crie dois objetos diferentes e imprima os atributos de cada um, confirmando que são independentes.
#Métodos básicos: Adicione à classe Pessoa um método aniversario() que soma 1 à idade do objeto, e um método apresentar() que retorna uma frase tipo "Olá, meu nome é {nome} e tenho {idade} anos".
#__str__: Adicione um método __str__ à classe Pessoa para que print(pessoa) mostre a apresentação formatada automaticamente.


class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade


    def aniversario(self):
        self.idade += 1
        

    def __str__(self):
        return f"Olá, meu nome é {self.nome} e tenho {self.idade} anos "



pessoa1 = Pessoa("Allan", 25)
pessoa2 = Pessoa("Samantha", 26)
pessoa1.aniversario()
print(pessoa1)

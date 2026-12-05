from Veiculo import Veiculo

# Crie uma subclasse Carro que herda de Veiculo e adiciona um atributo numero_portas. Use super().__init__() no construtor da subclasse.


class Carro(Veiculo):

    def __init__(self,marca,modelo,numero_portas):
        super().__init__(marca,modelo)
        self.numero_portas = numero_portas

    def emitir_som(self):
        print(f"som de Carro")




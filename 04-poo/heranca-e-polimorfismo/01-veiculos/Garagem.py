from Carro import Carro
from Moto import Moto

#Polimorfismo na prática: Crie uma lista contendo objetos Carro e Moto (da questão anterior) misturados. 
# Use um único for para chamar emitir_som() em cada um, sem usar if/isinstance para diferenciar os tipos.
class Garagem:

    def __init__(self):
        self.lista_veiculos = []

    def adicionar_veiculo(self, veiculo):
        self.lista_veiculos.append(veiculo)

    def imprimir_veiculos(self):
        if not self.lista_veiculos:
            print("A garagem está vazia.")
        
        for veiculo in self.lista_veiculos:
            veiculo.emitir_som()

minha_garagem = Garagem()

carro1 = Carro("Fiate","fusca", 2)
moto1 = Moto("honda", "CG 160")

minha_garagem.adicionar_veiculo(carro1)
minha_garagem.adicionar_veiculo(moto1)

minha_garagem.imprimir_veiculos()
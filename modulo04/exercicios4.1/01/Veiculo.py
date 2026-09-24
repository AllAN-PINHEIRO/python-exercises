#Herança básica: Crie uma classe Veiculo com marca, modelo e um método descricao() que retorna uma string com os dois. 
# Crie uma subclasse Carro que herda de Veiculo e adiciona um atributo numero_portas. Use super().__init__() no construtor da subclasse.

#Sobrescrita de método: Adicione a Veiculo um método emitir_som() que imprime "Som genérico de veículo". 
# Crie duas subclasses, Carro e Moto, cada uma sobrescrevendo emitir_som() com um som próprio.

class Veiculo:

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def descricao(self):
        return f"marca {self.marca} \nmodelo {self.modelo}"

    def emitir_som(self):
        print(f"Som generico de veiculo")





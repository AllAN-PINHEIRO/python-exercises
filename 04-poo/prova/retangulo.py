#Crie uma classe Retangulo com largura e altura, com métodos area() e perimetro(). 
# Adicione __str__ mostrando algo como "Retângulo 4x5 - Área: 20, Perímetro: 18".

class Retangulo:

    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura


    def area(self):
        area = self.largura * self.altura
        return area

    def perimentro(self):
        perimento = 2*(self.largura + self.altura)
        return perimento

    def __str__(self):
       return f"Retângulo {self.largura}x{self.altura} - Área: {self.area()}, Perímetro: {self.perimentro()}"


retangulo1 = Retangulo(4,5)
print(retangulo1)
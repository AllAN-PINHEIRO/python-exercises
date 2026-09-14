#Crie uma classe Fila que simula uma fila de atendimento (use uma lista internamente, mas encapsulada com _). 
# Métodos: entrar(nome) (adiciona ao final), chamar_proximo() (remove e retorna o primeiro da fila — cuidado com fila vazia), tamanho() (retorna quantas pessoas estão esperando).

class Fila:

    def __init__(self):
        self._fila = []


    def entrar(self, nome):
        self._fila.append(nome)

    def chamar_proximo(self):
        if not self._fila:
                return None
        return self._fila.pop(0)

    def tamanho(self):
        return len(self._fila)


fila1 = Fila()
fila1.entrar("julia")
fila1.entrar("Allan")
fila1.entrar("samantha")
fila1.entrar("alfredo")
print(fila1.chamar_proximo())
print(fila1.tamanho())


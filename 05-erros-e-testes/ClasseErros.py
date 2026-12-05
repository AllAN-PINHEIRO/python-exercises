#Desafio (testes com unittest): Pegue a função eh_primo do exercício anterior e escreva uma classe de teste usando unittest.TestCase, 
# com pelo menos 4 métodos de teste diferentes (números primos, números não-primos, casos de borda como 0, 1 e números negativos). Rode o arquivo e confirme que todos os testes passam.

import unittest

def eh_primo(numero):
    if numero <= 1:
        return False

    primo = True
    for i in range(2,numero):
        if numero % i == 0:
            primo = False
            break
    return primo

class testar_primo(unittest.TestCase):
    def test_numeros_primos(self):
        self.assertTrue(eh_primo(3))

    def test_numero_nao_primo(self):
        self.assertFalse(eh_primo(4))

    def test_borda(self):
        self.assertFalse(eh_primo(0))

    def test_numeros_negativos(self):
        self.assertFalse(eh_primo(-2))



if __name__ == "__main__":
    unittest.main()
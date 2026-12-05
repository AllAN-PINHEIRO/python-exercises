#Escreva uma classe de teste unittest.TestCase para a função calcular_media da questão anterior, com pelo menos 3 métodos de teste (incluindo o caso da lista vazia lançando exceção — 
# pesquise sobre assertRaises, que é usado exatamente para testar se uma exceção é lançada corretamente).
import unittest
from Calcular import calcular_media

class teste(unittest.TestCase):

    def test_lista_vazia(self):
        with self.assertRaises(ValueError):
            calcular_media([])

        
    def test_nao_numerico(self):
        with self.assertRaises(TypeError):
            calcular_media(["1,2,3,4"])


    def test_media_correta(self):
        self.assertEqual(calcular_media([2, 4, 6]), 4)

if __name__ == "__main__":
    unittest.main()


import unittest
from unittest.mock import patch

from Proposta import Proposta, StatusProposta

class TestProposta(unittest.TestCase):
    
    @patch('Proposta.Database')
    def setUp(self, MockDatabase):
        self.mock_db = MockDatabase.return_value
        self.proposta = Proposta()

    def test_calcular_valor_total_proposta(self):
        self.mock_db.consultar_valor_proposta_cliente.return_value = [(100.50,), (250.00,), (49.50,)]
        total = self.proposta.calcular_valor_total_proposta(1)
        self.assertEqual(total, 400.00)
        self.mock_db.consultar_valor_proposta_cliente.assert_called_once_with(1)

    def test_alterar_status_com_sucesso(self):
     
        self.mock_db.listar_propostas.return_value = [(101, 1, StatusProposta.RASCUNHO.value, "2026-10-01")]
        self.mock_db.salvar_status.return_value = True
        
        resultado = self.proposta.alterar_status(StatusProposta.ENVIADO, 101)
        
        self.assertEqual(self.proposta.status, StatusProposta.ENVIADO)
        self.assertTrue(resultado)
      
        self.mock_db.salvar_status.assert_called_once_with(StatusProposta.ENVIADO.value, 101)

    def test_deve_levantar_erro_ao_alterar_status_cancelado(self):
        
        self.mock_db.listar_propostas.return_value = [(101, 1, StatusProposta.CANCELADO.value, "2026-10-01")]
        
        with self.assertRaises(ValueError) as context:
             self.proposta.alterar_status(StatusProposta.ENVIADO, 101)
             
       
        self.assertEqual(str(context.exception), "Um evento cancelado não pode ter seu status alterado")
        
       
        self.mock_db.salvar_status.assert_not_called()

if __name__ == '__main__':
    unittest.main()
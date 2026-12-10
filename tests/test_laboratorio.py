import unittest
from laboratorio import simular_criptografia, simular_eventos, DADO

class TestLaboratorio(unittest.TestCase):
    def test_recuperacao(self):
        self.assertEqual(simular_criptografia()['recuperado'], DADO.decode())
    def test_cifra(self):
        r = simular_criptografia()
        self.assertNotEqual(r['original'], r['cifrado'])
    def test_eventos(self):
        self.assertEqual(len(simular_eventos().splitlines()), 6)
    def test_aviso(self):
        self.assertIn('Nenhum pagamento', simular_criptografia()['aviso'])

if __name__ == '__main__':
    unittest.main()

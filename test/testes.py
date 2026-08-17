import unittest

from src.vetor import Array


class TestArray(unittest.TestCase):

    def criar_vetor(self, valores):
        vetor = Array()
        vetor.inicializar_array(len(valores))

        for i in range(len(valores)):
            vetor.inserir(i, valores[i])

        return vetor

    # Testes da estrutura

    def test_inicializar_array(self):
        vetor = Array()
        vetor.inicializar_array(3)

        self.assertEqual(vetor.tamanho, 3)
        self.assertEqual(vetor.dados, [0.0, 0.0, 0.0])

    def test_inicializar_array_tamanho_invalido(self):
        vetor = Array()

        with self.assertRaises(ValueError):
            vetor.inicializar_array(0)

    def test_inserir(self):
        vetor = Array()
        vetor.inicializar_array(3)

        vetor.inserir(1, 5.5)

        self.assertEqual(vetor.dados, [0.0, 5.5, 0.0])

    def test_inserir_indice_invalido(self):
        vetor = Array()
        vetor.inicializar_array(3)

        with self.assertRaises(IndexError):
            vetor.inserir(3, 10.0)

    def test_buscar(self):
        vetor = self.criar_vetor([1.0, 2.0, 3.0])

        resultado = vetor.buscar(1)

        self.assertEqual(resultado, 2.0)

    def test_buscar_indice_invalido(self):
        vetor = self.criar_vetor([1.0, 2.0, 3.0])

        with self.assertRaises(IndexError):
            vetor.buscar(5)

    def test_remover(self):
        vetor = self.criar_vetor([1.0, 2.0, 3.0])

        vetor.remover(1)

        self.assertEqual(vetor.dados, [1.0, 0.0, 3.0])

    def test_remover_indice_invalido(self):
        vetor = self.criar_vetor([1.0, 2.0, 3.0])

        with self.assertRaises(IndexError):
            vetor.remover(3)

    # Testes matemáticos

    def test_multiplicar_escalar(self):
        vetor = self.criar_vetor([1.0, 2.0, 3.0])

        resultado = vetor.multiplicar_escalar(2)

        self.assertEqual(
            resultado.dados,
            [2.0, 4.0, 6.0]
        )

    def test_somar_vetores(self):
        vetor_a = self.criar_vetor([1.0, 2.0, 3.0])
        vetor_b = self.criar_vetor([4.0, 5.0, 6.0])

        resultado = vetor_a.somar_vetores(vetor_b)

        self.assertEqual(
            resultado.dados,
            [5.0, 7.0, 9.0]
        )

    def test_somar_vetores_dimensoes_diferentes(self):
        vetor_a = self.criar_vetor([1.0, 2.0])
        vetor_b = self.criar_vetor([3.0, 4.0, 5.0])

        with self.assertRaises(ValueError):
            vetor_a.somar_vetores(vetor_b)

    def test_produto_escalar(self):
        vetor_a = self.criar_vetor([1.0, 2.0, 3.0])
        vetor_b = self.criar_vetor([4.0, 5.0, 6.0])

        resultado = vetor_a.produto_escalar(vetor_b)

        self.assertEqual(resultado, 32.0)

    def test_produto_escalar_dimensoes_diferentes(self):
        vetor_a = self.criar_vetor([1.0, 2.0])
        vetor_b = self.criar_vetor([3.0, 4.0, 5.0])

        with self.assertRaises(ValueError):
            vetor_a.produto_escalar(vetor_b)

    def test_norma(self):
        vetor = self.criar_vetor([3.0, 4.0])

        resultado = vetor.norma()

        self.assertAlmostEqual(resultado, 5.0, places=4)

    def test_similaridade_cosseno(self):
        vetor_a = self.criar_vetor([1.0, 2.0, 3.0])
        vetor_b = self.criar_vetor([4.0, 5.0, 6.0])

        resultado = vetor_a.similaridade_cosseno(vetor_b)

        self.assertAlmostEqual(
            resultado,
            0.9746,
            places=4
        )

    def test_similaridade_vetor_nulo(self):
        vetor_a = self.criar_vetor([1.0, 2.0, 3.0])
        vetor_nulo = self.criar_vetor([0.0, 0.0, 0.0])

        with self.assertRaises(ValueError):
            vetor_a.similaridade_cosseno(vetor_nulo)

    def test_similaridade_dimensoes_diferentes(self):
        vetor_a = self.criar_vetor([1.0, 2.0])
        vetor_b = self.criar_vetor([3.0, 4.0, 5.0])

        with self.assertRaises(ValueError):
            vetor_a.similaridade_cosseno(vetor_b)

    # Teste com os valores apresentados no enunciado

    def test_exemplo_enunciado(self):
        vetor_a = self.criar_vetor([0.8, 0.2, 0.5, 0.9])
        vetor_b = self.criar_vetor([0.7, 0.1, 0.6, 0.8])

        resultado = vetor_a.similaridade_cosseno(vetor_b)

        self.assertAlmostEqual(
            resultado,
            0.9904,
            places=4
        )

    # Testes da maior similaridade

    def test_maior_similaridade(self):
        consulta = self.criar_vetor([1.0, 0.0, 0.0])

        vetor_a = self.criar_vetor([0.8, 0.2, 0.0])
        vetor_b = self.criar_vetor([0.0, 1.0, 0.0])
        vetor_c = self.criar_vetor([0.9, 0.1, 0.0])

        vetores = [vetor_a, vetor_b, vetor_c]

        indice, similaridade = consulta.maior_similaridade(vetores)

        self.assertEqual(indice, 2)
        self.assertAlmostEqual(
            similaridade,
            vetor_c.similaridade_cosseno(consulta),
            places=4
        )

    def test_maior_similaridade_dimensoes_diferentes(self):
        consulta = self.criar_vetor([1.0, 0.0])

        vetor_a = self.criar_vetor([0.8, 0.2])
        vetor_b = self.criar_vetor([0.5, 0.3, 0.2])

        with self.assertRaises(ValueError):
            consulta.maior_similaridade([vetor_a, vetor_b])


if __name__ == "__main__":
    unittest.main()
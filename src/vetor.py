class Array:

    def __init__(self):
        self.dados = []
        self.tamanho = 0

    def inicializar_array(self, tamanho):
        if tamanho <= 0:
            raise ValueError("O tamanho do array deve ser maior que zero.")

        self.tamanho = tamanho
        self.dados = [0.0] * tamanho

    def inserir(self, indice, valor):
        #verifica se a posição informada existe no array.
        if indice < 0 or indice >= self.tamanho:
            raise IndexError("Índice fora dos limites do array.")

        self.dados[indice] = float(valor)

    def imprimir(self):
        print("[", end="")

        #percorre o array para mostrar os valores armazenados.
        for i in range(self.tamanho):
            print(self.dados[i], end="")

            if i < self.tamanho - 1:
                print(", ", end="")

        print("]")

    def buscar(self, indice):
        if indice < 0 or indice >= self.tamanho:
            raise IndexError("Índice fora dos limites do array.")

        #retorna o valor que está na posição informada.
        return self.dados[indice]

    def remover(self, indice):
        if indice < 0 or indice >= self.tamanho:
            raise IndexError("Índice fora dos limites do array.")

        #o tamanho do array não muda a posição removida volta a ter o valor 0.0.
        self.dados[indice] = 0.0

    def multiplicar_escalar(self, escalar):
        resultado = Array()
        resultado.inicializar_array(self.tamanho)

        #cada posição do vetor é multiplicada pelo escalar.
        for i in range(self.tamanho):
            resultado.dados[i] = self.dados[i] * escalar

        return resultado

    def somar_vetores(self, outro):
        #a soma só pode ser feita entre vetores de mesma dimensão.
        if self.tamanho != outro.tamanho:
            raise ValueError(
                "Os vetores devem possuir a mesma dimensão."
            )

        resultado = Array()
        resultado.inicializar_array(self.tamanho)

        for i in range(self.tamanho):
            resultado.dados[i] = self.dados[i] + outro.dados[i]

        return resultado

    def produto_escalar(self, outro):
        if self.tamanho != outro.tamanho:
            raise ValueError(
                "Os vetores devem possuir a mesma dimensão."
            )

        resultado = 0.0

        #multiplica os valores das mesmas posições e acumula os resultados.
        for i in range(self.tamanho):
            resultado += self.dados[i] * outro.dados[i]

        return resultado

    def norma(self):
        soma = 0.0

        #soma o quadrado de cada elemento do vetor.
        for i in range(self.tamanho):
            soma += self.dados[i] ** 2

        #A raiz quadrada da soma resulta na norma do vetor.
        return soma ** 0.5

    def similaridade_cosseno(self, outro):
        if self.tamanho != outro.tamanho:
            raise ValueError(
                "Os vetores devem possuir a mesma dimensão."
            )

        norma_self = self.norma()
        norma_outro = outro.norma()

        #não podemos dividir por zero quando um dos vetores é um vetor nulo.
        if norma_self == 0 or norma_outro == 0:
            raise ValueError(
                "A similaridade de cosseno não pode "
                "ser calculada para vetor nulo."
            )

        produto = self.produto_escalar(outro)

        #fórmula da similaridade de cosseno: produto escalar / (norma do primeiro vetor
        #multiplicada pela norma do segundo).
        return produto / (norma_self * norma_outro)

    def maior_similaridade(self, vetores):
        #primeiro verificamos se todos os vetores possuem a mesma dimensão do vetor de consulta.
        for vetor in vetores:
            if self.tamanho != vetor.tamanho:
                raise ValueError(
                    "O vetor de consulta deve possuir a mesma "
                    "dimensão dos vetores armazenados."
                )

        maior = -1.0
        indice_maior = -1

        #compara o vetor de consulta com cada vetor armazenado.
        for i in range(len(vetores)):
            similaridade = self.similaridade_cosseno(vetores[i])

            if similaridade > maior:
                maior = similaridade
                indice_maior = i

        return indice_maior, maior
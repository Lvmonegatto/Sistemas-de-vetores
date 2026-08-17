from vetor import Array


# Guarda os vetores criados pelo usuário durante a execução.
vetores = []


def criar_vetor():
    try:
        tamanho = int(input("Informe o tamanho do vetor: "))

        vetor = Array()
        vetor.inicializar_array(tamanho)

        # Preenche cada posição do vetor com um valor informado.
        for i in range(tamanho):
            valor = float(input(f"Informe o valor da posição {i}: "))
            vetor.inserir(i, valor)

        vetores.append(vetor)

        print(f"Vetor {len(vetores) - 1} criado com sucesso!")

    except ValueError as erro:
        print(f"Erro: {erro}")


def exibir_vetores():
    if len(vetores) == 0:
        print("Nenhum vetor foi criado.")
        return

    print("\n-- Vetores armazenados--")

    for i in range(len(vetores)):
        print(f"Vetor {i}: ", end="")
        vetores[i].imprimir()


def selecionar_vetor(mensagem):
    if len(vetores) == 0:
        print("Nenhum vetor foi criado.")
        return None

    exibir_vetores()

    try:
        indice = int(input(mensagem))

        if indice < 0 or indice >= len(vetores):
            print("Índice de vetor inválido.")
            return None

        return vetores[indice]

    except ValueError:
        print("Digite um número inteiro.")
        return None


def multiplicar_por_escalar():
    vetor = selecionar_vetor("Escolha o vetor: ")

    if vetor is None:
        return

    try:
        escalar = float(input("Informe o valor do escalar: "))

        resultado = vetor.multiplicar_escalar(escalar)

        print("\nResultado:")
        resultado.imprimir()

    except ValueError as erro:
        print(f"Erro: {erro}")


def somar_vetores():
    primeiro = selecionar_vetor("Escolha o primeiro vetor: ")

    if primeiro is None:
        return

    segundo = selecionar_vetor("Escolha o segundo vetor: ")

    if segundo is None:
        return

    try:
        resultado = primeiro.somar_vetores(segundo)

        print("\nResultado da soma:")
        resultado.imprimir()

    except ValueError as erro:
        print(f"Erro: {erro}")


def calcular_produto_escalar():
    primeiro = selecionar_vetor("Escolha o primeiro vetor: ")

    if primeiro is None:
        return

    segundo = selecionar_vetor("Escolha o segundo vetor: ")

    if segundo is None:
        return

    try:
        resultado = primeiro.produto_escalar(segundo)

        print(f"\nProduto escalar: {resultado}")

    except ValueError as erro:
        print(f"Erro: {erro}")


def calcular_norma():
    vetor = selecionar_vetor("Escolha o vetor: ")

    if vetor is None:
        return

    resultado = vetor.norma()

    print(f"\nNorma do vetor: {resultado:.4f}")


def calcular_similaridade():
    primeiro = selecionar_vetor("Escolha o primeiro vetor: ")

    if primeiro is None:
        return

    segundo = selecionar_vetor("Escolha o segundo vetor: ")

    if segundo is None:
        return

    try:
        resultado = primeiro.similaridade_cosseno(segundo)

        print(f"\nSimilaridade de cosseno: {resultado:.4f}")

    except ValueError as erro:
        print(f"Erro: {erro}")


def encontrar_maior_similaridade():
    if len(vetores) == 0:
        print("Nenhum vetor foi criado.")
        return

    print("\n-- Vetor de consulta --")

    try:
        tamanho = int(input("Informe o tamanho do vetor de consulta: "))

        consulta = Array()
        consulta.inicializar_array(tamanho)

        for i in range(tamanho):
            valor = float(input(f"Informe o valor da posição {i}: "))
            consulta.inserir(i, valor)

        indice, similaridade = consulta.maior_similaridade(vetores)

        print("\n-- Resultado --")
        print(f"Vetor mais similar: Vetor {indice}")
        print(f"Similaridade: {similaridade:.4f}")

        print("Vetor encontrado:")
        vetores[indice].imprimir()

    except ValueError as erro:
        print(f"Erro: {erro}")


def menu():
    while True:
        print("\n-- Sistema de Vetores --")
        print("1 - Criar vetor")
        print("2 - Exibir vetores")
        print("3 - Multiplicar vetor por escalar")
        print("4 - Somar dois vetores")
        print("5 - Produto escalar")
        print("6 - Calcular norma")
        print("7 - Similaridade de cosseno")
        print("8 - Encontrar vetor mais similar")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            criar_vetor()

        elif opcao == "2":
            exibir_vetores()

        elif opcao == "3":
            multiplicar_por_escalar()

        elif opcao == "4":
            somar_vetores()

        elif opcao == "5":
            calcular_produto_escalar()

        elif opcao == "6":
            calcular_norma()

        elif opcao == "7":
            calcular_similaridade()

        elif opcao == "8":
            encontrar_maior_similaridade()

        elif opcao == "0":
            print("Encerrando o programa...")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
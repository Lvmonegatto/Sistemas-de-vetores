# Sistema de Vetores

Trabalho desenvolvido para a disciplina de **Estrutura de Dados**.

O projeto consiste no desenvolvimento de uma aplicação capaz de criar, armazenar e manipular vetores de números reais utilizando **arrays** como estrutura de dados.

Além das operações básicas de manipulação do array, o sistema implementa operações matemáticas entre vetores, como multiplicação por escalar, soma, produto escalar, cálculo da norma e similaridade de cosseno.

---

# Objetivo

O objetivo do trabalho é desenvolver uma aplicação que utilize arrays para armazenar vetores de números reais e permita realizar operações sobre seus elementos utilizando principalmente o acesso por índice.

A proposta busca demonstrar na prática:

- criação de uma estrutura para armazenamento de dados;
- utilização de arrays para armazenar elementos do mesmo tipo;
- acesso aos elementos por meio de índices;
- inserção e consulta de valores;
- manipulação dos elementos armazenados;
- implementação manual de operações matemáticas;
- tratamento de situações inválidas;
- criação de testes para verificar o funcionamento da estrutura.

As operações matemáticas foram implementadas diretamente no código, sem utilizar bibliotecas externas que realizem diretamente os cálculos solicitados.

---

# Funcionalidades do sistema

O programa permite ao usuário:

1. Criar um vetor informando sua dimensão;
2. Informar os valores reais de cada posição;
3. Armazenar vários vetores durante a execução;
4. Exibir os vetores armazenados;
5. Multiplicar um vetor por um valor escalar;
6. Calcular a soma de dois vetores;
7. Calcular o produto escalar entre dois vetores;
8. Calcular a norma de um vetor;
9. Calcular a similaridade de cosseno entre dois vetores;
10. Informar um vetor de consulta e encontrar, entre os vetores armazenados, aquele que possui maior similaridade.

---

# Estrutura do projeto

O projeto está organizado da seguinte forma:

```text
Estrutura de Dados/
│
├── src/
│   ├── vetor.py
│   └── main.py
│
├── test/
││   └── testes.py
│
├── README.md
└── .gitignore
```

## `src/vetor.py`

É o arquivo principal da estrutura de dados.

Nele está implementada a classe `Array`, responsável por armazenar os valores dos vetores e realizar as operações solicitadas no trabalho.

A classe possui dois atributos principais:

```python
self.dados
self.tamanho
```

`dados` armazena os valores do vetor, enquanto `tamanho` indica a quantidade de posições existentes no array.

## `src/main.py`

Contém o funcionamento do sistema e a interação com o usuário.

O arquivo possui um menu pelo qual o usuário pode escolher qual operação deseja realizar.

## `test/testes.py`

Contém os testes automatizados utilizados para verificar as operações implementadas na classe `Array`.

Os testes foram desenvolvidos utilizando o módulo `unittest` da biblioteca padrão do Python.

---

# Métodos principais da estrutura

A classe `Array` possui os métodos solicitados no enunciado.

## `inicializar_array`

Responsável por criar o array com o tamanho informado.

Exemplo:

```python
vetor = Array()
vetor.inicializar_array(3)
```

Depois da inicialização, o array possui três posições:

```text
[0.0, 0.0, 0.0]
```

Os valores são inicializados com `0.0` porque os elementos armazenados são números reais.

O programa também verifica se o tamanho informado é válido. Valores menores ou iguais a zero não são aceitos.

---

## `inserir`

Responsável por inserir um valor em uma posição específica do array.

Exemplo:

```python
vetor.inserir(0, 5.5)
```

O resultado será:

```text
[5.5, 0.0, 0.0]
```

O método utiliza o índice informado para acessar diretamente a posição correspondente.

Também é feita uma verificação para impedir que seja utilizada uma posição que não existe no array.

---

## `imprimir`

Responsável por exibir os valores armazenados no vetor.

A função percorre o array utilizando seus índices para mostrar cada elemento.

Exemplo:

```text
[1.0, 2.0, 3.0]
```

A implementação não depende do `print` direto da lista para representar o vetor. Os elementos são percorridos individualmente.

---

## `buscar`

Permite consultar o valor armazenado em uma determinada posição.

Exemplo:

```python
valor = vetor.buscar(1)
```

Para:

```text
[10.0, 20.0, 30.0]
```

o resultado será:

```text
20.0
```

Assim como na inserção, o método verifica se o índice informado está dentro dos limites do array.

---

## `remover`

Remove o valor de uma determinada posição.

Como o array possui tamanho fixo após sua inicialização, a remoção não diminui sua dimensão.

Em vez disso, a posição é preenchida novamente com `0.0`.

Por exemplo:

```text
Antes:

[10.0, 20.0, 30.0]

remover(1)

Depois:

[10.0, 0.0, 30.0]
```

Essa decisão mantém a estrutura do array e seu tamanho original.

---

# Tecnologias utilizadas

O projeto foi desenvolvido utilizando:

### Python 3

A linguagem Python foi escolhida para implementar a estrutura e o sistema.

### Arrays

Os vetores são armazenados utilizando listas do Python como estrutura concreta de armazenamento.

Apesar de Python possuir estruturas de dados mais avançadas, neste trabalho foi utilizada uma estrutura simples para que fosse possível trabalhar diretamente com as posições e índices dos elementos.

As operações solicitadas são realizadas percorrendo os elementos do array.

### `unittest`

O módulo `unittest`, disponível na biblioteca padrão do Python, foi utilizado para criar os testes automatizados.

Não foram utilizadas bibliotecas externas para realizar diretamente:

- produto escalar;
- norma;
- soma de vetores;
- multiplicação por escalar;
- similaridade de cosseno.

Esses cálculos foram implementados no próprio projeto.

---

# Como executar

## Pré-requisito

É necessário possuir o **Python 3** instalado.

Para verificar a instalação:

```bash
python --version
```

---

## Executando o sistema

Na pasta principal do projeto:

```text
C:\Estrutura de Dados>
```

execute:

```bash
python src/main.py
```

O programa apresentará o menu:

```text
-- Sistema de vetores --
1 - Criar vetor
2 - Exibir vetores
3 - Multiplicar vetor por escalar
4 - Somar dois vetores
5 - Produto escalar
6 - Calcular norma
7 - Similaridade de cosseno
8 - Encontrar vetor mais similar
0 - Sair
```

O usuário pode escolher uma das opções informando o número correspondente.

---

# Operações matemáticas

## Multiplicação por escalar

A multiplicação por escalar recebe um vetor e um número real.

Para:

```text
A = [a₀, a₁, ..., aₙ₋₁]
```

e um escalar `k`, é produzido um novo vetor:

```text
B = [k·a₀, k·a₁, ..., k·aₙ₋₁]
```

Exemplo:

```text
A = [1.0, 2.0, 3.0]

k = 2

B = [2.0, 4.0, 6.0]
```

O resultado é armazenado em um novo objeto `Array`, sem alterar o vetor original.

---

# Soma de vetores

A soma é realizada elemento por elemento.

Para:

```text
A = [1.0, 2.0, 3.0]

B = [4.0, 5.0, 6.0]
```

temos:

```text
C = A + B

C = [1.0 + 4.0,
     2.0 + 5.0,
     3.0 + 6.0]

C = [5.0, 7.0, 9.0]
```

A operação somente pode ser realizada quando os dois vetores possuem a mesma dimensão.

Caso contrário, o programa apresenta uma mensagem de erro.

Exemplo:

```text
Erro: Os vetores devem possuir a mesma dimensão.
```

---

# Produto escalar

O produto escalar é calculado multiplicando os elementos correspondentes dos dois vetores e somando os resultados.

Para:

```text
A = [1.0, 2.0, 3.0]

B = [4.0, 5.0, 6.0]
```

o cálculo realizado é:

```text
A · B

= (1 × 4) + (2 × 5) + (3 × 6)

= 4 + 10 + 18

= 32
```

Resultado:

```text
Produto escalar: 32.0
```

A implementação percorre os dois arrays e realiza as multiplicações utilizando os elementos armazenados em cada posição.

Não é utilizada uma função pronta para calcular o produto escalar.

---

# Norma do vetor

A norma euclidiana de um vetor é calculada pela raiz quadrada da soma dos quadrados de seus elementos.

A fórmula utilizada é:

```text
||A|| = √(a₀² + a₁² + ... + aₙ₋₁²)
```

Por exemplo:

```text
A = [3.0, 4.0]
```

Então:

```text
||A|| = √(3² + 4²)

||A|| = √(9 + 16)

||A|| = √25

||A|| = 5
```

Resultado apresentado pelo programa:

```text
Norma do vetor: 5.0000
```

O cálculo é feito percorrendo o array e acumulando o quadrado de cada elemento.

---

# Similaridade de cosseno

A similaridade de cosseno é utilizada para verificar a proximidade entre dois vetores.

A fórmula utilizada é:

```text
sim(A,B) = (A · B) / (||A|| × ||B||)
```

Primeiro são calculados:

1. O produto escalar entre os vetores;
2. A norma do primeiro vetor;
3. A norma do segundo vetor.

Depois esses valores são utilizados na fórmula da similaridade.

Por exemplo:

```text
A = [1.0, 2.0, 3.0]

B = [4.0, 5.0, 6.0]
```

O programa calcula:

```text
A · B = 32
```

e utiliza as normas dos dois vetores para chegar ao resultado:

```text
Similaridade de cosseno: 0.9746
```

O resultado é apresentado com quatro casas decimais.

## Vetor nulo

Existe uma situação especial quando um dos vetores é nulo.

Exemplo:

```text
A = [0.0, 0.0, 0.0]
```

Nesse caso, sua norma é `0` e a fórmula da similaridade teria uma divisão por zero.

Por isso, o programa identifica essa situação e rejeita a operação:

```text
Erro: A similaridade de cosseno não pode ser calculada para vetor nulo.
```

---

# Maior similaridade

Uma das funcionalidades do sistema é encontrar, entre vários vetores armazenados, aquele que possui maior similaridade com um vetor de consulta.

O processo funciona da seguinte maneira:

1. O usuário informa o tamanho do vetor de consulta;
2. Os valores do vetor são informados;
3. O programa percorre os vetores armazenados;
4. A similaridade de cosseno é calculada entre a consulta e cada vetor;
5. O maior valor encontrado é armazenado;
6. Ao final, o índice do vetor mais similar é apresentado.

Por exemplo, considerando:

```text
Vetor de consulta:

[1.0, 0.0, 0.0]
```

e os vetores armazenados:

```text
Vetor 0: [0.8, 0.2, 0.0]

Vetor 1: [0.0, 1.0, 0.0]

Vetor 2: [0.9, 0.1, 0.0]
```

o programa calcula a similaridade da consulta com cada um deles e identifica o vetor com maior resultado.

O resultado é apresentado no formato:

```text
===== RESULTADO =====
Vetor mais similar: Vetor 2
Similaridade: 0.9939
Vetor encontrado:
[0.9, 0.1, 0.0]
```

A comparação é realizada manualmente percorrendo os vetores armazenados.

---

# Tratamento de erros

O programa possui algumas verificações para evitar operações inválidas.

### Tamanho inválido

Não é permitido inicializar um array com tamanho menor ou igual a zero.

```text
Erro: O tamanho do array deve ser maior que zero.
```

### Índice inválido

As operações de inserção, busca e remoção verificam se o índice está dentro dos limites do array.

```text
Erro: Índice fora dos limites do array.
```

### Dimensões diferentes

Operações entre dois vetores, como soma e produto escalar, exigem que os vetores possuam a mesma dimensão.

```text
Erro: Os vetores devem possuir a mesma dimensão.
```

### Vetor nulo

A similaridade de cosseno não é calculada quando um dos vetores possui apenas valores `0.0`.

```text
Erro: A similaridade de cosseno não pode ser calculada para vetor nulo.
```

### Entrada inválida

O programa também trata valores que não podem ser convertidos para números e opções inexistentes no menu.

---

# Testes

Os testes automatizados foram desenvolvidos utilizando o módulo `unittest`.

O arquivo de testes está localizado em:

```text
test/testes.py
```

Para executar os testes:

```bash
python -m unittest discover -s test -p "testes.py"
```

Resultado obtido:

```text
....................
----------------------------------------------------------------------
Ran 20 tests in 0.002s

OK
```

O resultado `OK` indica que todos os testes encontrados foram executados sem falhas.

## Conjunto de testes

| Funcionalidade | Quantidade |
|---|---:|
| Inicialização do array | 2 |
| Inserção | 2 |
| Busca | 2 |
| Remoção | 2 |
| Multiplicação por escalar | 1 |
| Soma de vetores | 2 |
| Produto escalar | 2 |
| Norma | 1 |
| Similaridade de cosseno | 4 |
| Maior similaridade | 2 |
| **Total** | **20** |

Os testes incluem tanto situações esperadas quanto situações inválidas.

Entre os casos testados estão:

- inicialização com tamanho válido;
- inicialização com tamanho inválido;
- inserção de valores;
- inserção em índice inválido;
- busca de valores;
- busca em índice inválido;
- remoção de valores;
- remoção em índice inválido;
- multiplicação por escalar;
- soma de vetores;
- soma de vetores com dimensões diferentes;
- produto escalar;
- produto escalar com dimensões diferentes;
- cálculo da norma;
- similaridade de cosseno;
- similaridade com vetor nulo;
- similaridade entre vetores de dimensões diferentes;
- exemplo apresentado no enunciado;
- busca pelo vetor mais similar;
- busca de maior similaridade com dimensões diferentes.

---

# Observação sobre o exemplo do enunciado

Durante os testes, também foi utilizado o exemplo de similaridade apresentado no enunciado:

```text
A = [0.8, 0.2, 0.5, 0.9]

B = [0.7, 0.1, 0.6, 0.8]
```

Aplicando a fórmula:

```text
sim(A,B) = (A · B) / (||A|| × ||B||)
```

o resultado calculado pelo programa é aproximadamente:

```text
0.9904
```

Esse valor foi utilizado no teste automatizado para verificar o cálculo da implementação.

---

# Referências de pesquisa

Durante o desenvolvimento do projeto foram consultadas referências relacionadas à linguagem Python, classes, testes automatizados e similaridade de cosseno.

## Python

### Python Documentation — Classes

https://docs.python.org/3/tutorial/classes.html

Documentação utilizada para consulta sobre classes, objetos, atributos e métodos em Python.

### Python Documentation — unittest

https://docs.python.org/3/library/unittest.html

Documentação utilizada para consulta sobre criação e execução de testes automatizados.

## Similaridade de cosseno

### Stack Overflow — Cosine Similarity between 2 Number Lists

https://stackoverflow.com/questions/18424228/cosine-similarity-between-2-number-lists

Discussão utilizada como referência para compreender o cálculo da similaridade de cosseno entre listas de números.

### Stack Overflow — Vectorized cosine similarity calculation in Python

https://stackoverflow.com/questions/34070278/vectorized-cosine-similarity-calculation-in-python

Discussão utilizada como referência complementar sobre cálculo de similaridade de cosseno.

# Youtube - O que é self em Python?

https://www.youtube.com/watch?v=zJgiiCLV_Yo&t=49s

# Reddit - Alguém podia explicar a utilização do "self" quando se fala em classes?

https://www.reddit.com/r/learnpython/comments/k9f4q7/could_someone_explain_the_use_of_self_when_it/?tl=pt-pt

'''
Exercício 6 – Desempacotamento com *
Intermediário
Considere a tupla abaixo:

Seu programa deverá:
1. Armazenar o primeiro elemento na variável modelo.
2. Armazenar o último elemento na variável cor.
3. Armazenar todos os elementos intermediários na variável caracteristicas, utilizando *.
4. Imprimir as três variáveis.
Resultado esperado:

Modelo: Himalayan
Características: [2026, 450, 17, 25]
Cor: Azul

Dica: experimente utilizar:
primeiro, *meio, ultimo = dados
'''
dados = (
    'Himalayan',
    2026,
    450,
    17,
    25,
    'Azul'
)

# 1. Armazenar o primeiro elemento na variável modelo.
# 2. Armazenar o último elemento na variável cor.
# 3. Armazenar todos os elementos intermediários na variável caracteristicas, utilizando *.
modelo, *caracteristicas, cor = dados

# 4. Imprimir as três variáveis.
print(modelo)
print(caracteristicas)
print(cor)

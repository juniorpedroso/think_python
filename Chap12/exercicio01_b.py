''' Exercício 01 '''

texto = "moto carro moto avião carro moto"

# criando um dicionário vazio
cont_palavras = {}

# separando as palavras em uma lista
palavras = texto.split()

# loop pelas palavras da lista

for palavra in palavras:
    # esta linha de código verifica se a a palavra existe, se não cria uma chave nova, se sim, incrementa em 1
    cont_palavras[palavra] = cont_palavras.get(palavra, 0) + 1

# impressão do dicionário
for chave, valor in cont_palavras.items():
    print(f'{chave}: {valor}')
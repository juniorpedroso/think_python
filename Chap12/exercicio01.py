'''
Nível 1 – Básico
Exercício 1 – Contador de palavras
Crie um programa que receba o texto abaixo:
Seu programa deverá:
1. Separar as palavras utilizando split().
2. Criar um dicionário vazio.
3. Contar quantas vezes cada palavra aparece.
4. Exibir o dicionário no final.

Resultado esperado:
moto: 3
carro: 2
avião: 1
'''
texto = "moto carro moto avião carro moto"

# criando um dicionário vazio
cont_palavras = {}

# separando as palavras em uma lista
palavras = texto.split()

# loop pelas palavras da lista
for palavra in palavras:
    # verifica se a palavra está no dicionário, se não estiver cria uma nova chave
    if palavra not in cont_palavras:
        cont_palavras[palavra] = 1
    # se a palavra estiver no dicionário, incrementa o contador
    else:
        cont_palavras[palavra] += 1

# impressão do dicionário
for chave, valor in cont_palavras.items():
    print(f'{chave}: {valor}')

'''
Exercício 8 – Desafio final: Gerador automático de frases
Desafio principal
Agora vamos juntar praticamente tudo o que aprendemos neste capítulo.

Crie um programa que utilize o texto abaixo como base.

O programa deverá:
1. Transformar o texto em palavras.
2. Criar um dicionário de sucessores.
3. Utilizar random.choice() para escolher as próximas palavras.
4. Permitir que o usuário escolha a palavra inicial.
5. Perguntar quantas palavras deseja gerar.
6. Gerar uma sequência de palavras utilizando as relações encontradas no texto.
7. Tratar situações em que uma palavra não possui sucessores.
Desafio extra: tente modificar o programa para utilizar trigramas, ou seja, considerar duas palavras anteriores para escolher a próxima palavra.

Esse último desafio é especialmente interessante porque exige que você utilize listas, tuplas, dicionários, funções e números aleatórios em conjunto.

'''
import random

texto = """
a himalayan é uma excelente motocicleta
a himalayan é confortável para viagens
a himalayan possui um excelente motor
a interceptor é uma motocicleta potente
a interceptor possui um motor forte
a meteor é confortável para passeios
a meteor possui um motor econômico
"""

# 1. Transformar o texto em palavras.
palavras = texto.split()

# 2. Criar um dicionário de sucessores.
sucessor_map = {}

for i in range(len(palavras) - 1):

    primeira = palavras[i]
    segunda = palavras[i + 1]
    
    if primeira not in sucessor_map:
        # coloca uma lista no valor
        sucessor_map[primeira] = [segunda]
    
    else:
        sucessor_map[primeira].append(segunda)

# for chave, valor in sucessor_map.items():
#     print(f'{chave}: {valor}')

# Função para receber uma palavra que está no texto
def recebe_palavra(palavras):
    try:
        while True:
            nova_palavra = input('Digite uma palavra: ').strip().lower()
            if nova_palavra in palavras:
                return nova_palavra

            else:
                print('Palavra não é válida!')


    except ValueError:
        print('Digite uma palavra que esteja no texto.')
        return -1


palavras_validas = list(sucessor_map.keys())
palavra = recebe_palavra(palavras_validas)
qtd_palavras = int(input('Digite a quantidade de palavras: '))

# impressão da frase
print('<< FRASE ALEATÓRIA >>')
print(palavra, end=' ')
for i in range(qtd_palavras - 1):
    sucessores = sucessor_map[palavra]
    palavra = random.choice(sucessores)
    print(palavra, end=' ')

print()
print('-' * 30)


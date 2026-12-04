'''
Exercício 7 – Análise de Markov
Utilize o texto abaixo:
Seu programa deverá:
1. Criar um dicionário de sucessores.
2. Identificar quais palavras podem aparecer depois de cada palavra.
3. Permitir que o usuário digite uma palavra.
4. Mostrar as possíveis palavras seguintes.
5. Escolher uma delas aleatoriamente utilizando random.choice().

'''
import random

texto = """
a himalayan é confortável
a himalayan é potente
a himalayan é econômica
a interceptor é potente
a meteor é confortável
"""
palavras = texto.split()

successor_map = {}

# Criando o dicionário de sucessores
for i in range(len(palavras) - 1):

    primeira = palavras[i]
    segunda = palavras[i + 1]

    # verifica se a primeira palavra está no dicionário
    if primeira not in successor_map:
        # se não estiver, cria uma nova chave e o valor é a palavra sequinte
        successor_map[primeira] = [segunda]

    else:
        # se já estiver no dicionário, acrescenta a palavra seguinte no valor
        successor_map[primeira].append(segunda)

print('-' * 30)
print('Palavras seguintes:')
for chave, valor in successor_map.items():
    print(f'{chave}: {valor}')
print('-' * 30)

# função para receber uma palavra que está no texto
def recebe_palavra(palavras):

    try:
        while True:
            nova_palavra = input('Digite uma palavra: ').strip().lower()
            if nova_palavra in palavras:
                return nova_palavra

            else:
                print('Palavra não encontrada. Tente novamente.')
            
    except ValueError:
            print('Digite uma palavra que esteja no texto')
            return -1

# Assim, você garante que a palavra escolhida tenha sucessores disponíveis.
palavras_validas = list(successor_map.keys())
palavra = recebe_palavra(palavras_validas)

possiveis_seguintes = successor_map[palavra]
print(possiveis_seguintes)

# Impressão da frase criado
print(palavra, end=' ')
for i in range(5):

    sucessores = successor_map[palavra]
    # escolhe aleatoriamente a próxima palavra dentro da lista sucessores
    palavra = random.choice(sucessores)

    print(palavra, end=" ")


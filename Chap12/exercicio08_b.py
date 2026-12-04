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


# Função para receber uma palavra que está no texto
def recebe_palavra(palavras):
    while True:
        nova_palavra = input('Digite uma palavra: ').strip().lower()

        if nova_palavra in palavras:
            return nova_palavra

        print('Palavra não é válida!')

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

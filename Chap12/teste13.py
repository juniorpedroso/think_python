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

    if primeira not in successor_map:
        successor_map[primeira] = [segunda]

    else:
        successor_map[primeira].append(segunda)


# Gerando um texto
palavra = "a"

print("Texto gerado:")

print(palavra, end=" ")

for i in range(10):

    sucessores = successor_map.get(palavra)

    if not sucessores:
        break

    palavra = random.choice(sucessores)

    print(palavra, end=" ")

print()

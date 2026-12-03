texto = """
a himalayan é uma moto
a himalayan é confortável
a himalayan é uma moto
"""

palavras = texto.split()

contador = {}

for i in range(len(palavras) - 1):

    bigrama = (palavras[i], palavras[i + 1])

    if bigrama not in contador:
        contador[bigrama] = 1

    else:
        contador[bigrama] += 1

for chave, valor in contador.items():
    print(f'{' '.join(chave).ljust(15)} -> {valor}')

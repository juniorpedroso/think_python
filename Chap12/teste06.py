texto = """
Himalayan é uma moto.
Himalayan é confortável.
Himalayan é uma boa moto.
"""

palavras = texto.lower().replace(".", "").split()

contador = {}

for palavra in palavras:

    if palavra not in contador:
        contador[palavra] = 1

    else:
        contador[palavra] += 1

print(contador)
for chave, valor in contador.items():
    print(f'{chave}: {valor}')

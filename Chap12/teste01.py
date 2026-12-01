texto = "moto moto carro moto carro avião"
palavras = texto.split()
print(palavras)
palavras_unicas = {}

for palavra in palavras:
    palavras_unicas[palavra] = 1

print(palavras_unicas)

print(f'Total de palavras únicas: {len(palavras_unicas)}')


texto = """
moto moto carro avião
moto carro carro avião
moto avião carro
"""
# lista com as palavras

palavras = texto.split()

# Dicionário para contagem de palavras
cont_palavras = {}

# Loop pelas palavras para contar sua frequência
for palavra in palavras:
    cont_palavras[palavra] = cont_palavras.get(palavra, 0) + 1

# 1. Exibir a frequência das palavras
print('Frequência das palavras')

for palavra, frequencia in cont_palavras.items():
    print(f'{palavra}: {frequencia}')

print('-' * 30)

itens = sorted(
    cont_palavras.items(),
    key=lambda t: t[1],
    reverse=True
)

print('Palavras ordenadas por frequência:')

for palavra, frequencia in itens:
    print(f'{palavra.capitalize()}: {frequencia}')

# 4. Exibir as três palavras mais frequentes
print('-' * 30)
print('Três palavras mais frequentes:')

for palavra, frequencia in itens[:3]:
    print(f'{palavra.capitalize()}: {frequencia}')

'''
Exercício 3 – Identificando as palavras mais frequentes
Utilize o texto abaixo

Seu programa deverá:
1. Contar a frequência de cada palavra.
2. Ordenar as palavras pela frequência.
3. Mostrar as três palavras mais frequentes.
Dica: utilize sorted(), items() e reverse=True.
'''

texto = """
moto moto carro avião
moto carro carro avião
moto avião carro
"""
# lista com as palavras
palavras = texto.split()

# dicionário para contagem de palavras
cont_palavras = {}

# loop pelas palavras para contar sua frequência
for palavra in palavras:
    cont_palavras[palavra] = cont_palavras.get(palavra, 0) + 1

# 1. Contar a frequência das papalvras
print('Frequência das palavras')
for chave, valor in cont_palavras.items():
    print(f'{chave}: {valor}')
print('-' * 30)

def segundo_elemento(t):
    return t[1]

itens = sorted(
    cont_palavras.items(),
    key=segundo_elemento,
    reverse=True
)

for palavra, frequencia in itens:
    print(f'{palavra.capitalize()}: {frequencia}')

print('Três palavras mais frequentes:')
for palavra, frequencia in itens[:3]:
    print(f'{palavra.capitalize()}: {frequencia}')

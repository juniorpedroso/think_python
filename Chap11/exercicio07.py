'''
Exercício 7 – Combinando tuplas com zip()
Intermediário / Avançado
Crie duas tuplas:

Seu programa deverá combinar as duas tuplas utilizando zip().
Depois, percorra o resultado utilizando for e imprima o modelo e seu respectivo preço.
Resultado esperado:

Himalayan - R$ 30.000
Interceptor - R$ 25.000
Meteor - R$ 22.000
Classic - R$ 21.000

Desafio adicional: calcule e imprima o preço médio das motocicletas.
'''
motos = (
    'Himalayan',
    'Interceptor',
    'Meteor',
    'Classic'
)

precos = (
    30000,
    25000,
    22000,
    21000
)

def formatar_brasil(valor, decimais=0):
    """Formata um número no padrão brasileiro (1.234,56)"""
    texto = f'{valor:,.{decimais}f}'
    return texto.replace(',', 'X').replace('.', ',').replace('X', '.')

# for moto, preco in zip(motos, precos):
#     print(f'{moto} - R$ {preco:,}'.replace(',','.'))

for moto, preco in zip(motos, precos):
    print(f'{moto} - R$ {formatar_brasil(preco)}')

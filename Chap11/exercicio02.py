'''
Exercício 2 – Acessando elementos
Fácil
Crie uma tupla contendo os seguintes modelos de motocicletas:
motos = (    'Himalayan',    'Interceptor',    'Meteor',    'Classic',    'Continental')



Seu programa deverá:
1. Imprimir o primeiro elemento.
2. Imprimir o último elemento.
3. Imprimir o segundo e o terceiro elementos.
4. Imprimir a tupla na ordem inversa.
5. Mostrar quantos elementos existem na tupla.
Dica: utilize índices, slicing e len().
'''
motos = (
        'Himalayan',
        'Interceptor',
        'Meteor',
        'Classic',
        'Continental'
        )

# 1. Imprimir o primeiro elemento.
print(f'Primeiro elemento: {motos[0]}')

# 2. Imprimir o último elemento.
print(f'Último elemento: {motos[-1]}')

# 3. Imprimir o segundo e o terceiro elementos.
print(f'Segundo e terceiro elementos: {motos[1:3]}')

# 4. Imprimir a tupla na ordem inversa.
print(f'Tupla na ordem inversa: {motos[::-1]}')

# 5. Mostrar quantos elementos existem na tupla.
print(f'Existem {len(motos)} elementos na tupla')

# 6. Imprimir os 3 primeiros modelos.
print(f'Os três primeiros modelos: {motos[:3]}')

# 7. Os dois últimos modelos.
print(f'Os dois últimos modelos: {motos[-2:]}')

# 8. Todos os modelos, exceto o primeiro.
print(f'Todos os modelos, exceto o primeiro: {motos[1:]}')

# 9. Os modelos nas posições alternadas (primeiro, terceiro e quinto).
print(f'Os modelos nas posições primeiro, terceiro e quinto: {motos[::2]}')

# Extra: desempacotamento
print('Modelos disponíveis:', *motos, sep='\n- ')
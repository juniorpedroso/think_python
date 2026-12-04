'''
Exercício 6 – Gerador de bigramas
Utilize o texto abaixo

Seu programa deverá:
1. Separar o texto em palavras.
2. Identificar todos os pares consecutivos.
3. Armazenar os pares em um dicionário.
4. Contar quantas vezes cada par aparece.
Dica: utilize tuplas como chaves do dicionário.
'''

texto = """
a himalayan é confortável
a himalayan é potente
a interceptor é potente
"""
# 1. Separar o texto em palavras.
palavras = texto.split()
pares = {}

for i in range(len(palavras) -1):

    # 2. Identificar todos os pares consecutivos.
    par = (palavras[i], palavras[i + 1])
    
    # 3. Armazenar os pares em um dicionário.
    # 4. Contar quantas vezes cada par aparece.
    pares[par] = pares.get(par, 0) + 1

for par, frequencia in pares.items():
    print(f'{par}: {frequencia}')

'''
Exercício 3 – Operações com tuplas
Fácil / Intermediário
Crie a seguinte tupla:
numeros = (10, 20, 30, 10, 40, 10, 50, 60)

Seu programa deverá:
1. Mostrar quantos elementos existem.
2. Verificar se o número 30 existe.
3. Verificar se o número 100 existe.
4. Contar quantas vezes o número 10 aparece.
5. Encontrar a posição do número 50.
6. Criar uma nova tupla contendo os números 70 e 80, concatenando-a com a original.
Resultado esperado para algumas operações:

Quantidade de elementos: 8
O número 30 existe? True
O número 100 existe? False
O número 10 aparece: 3 vezes
Posição do número 50: 6
'''

numeros = (10, 20, 30, 10, 40, 10, 50, 60)

# 1. Mostrar quantos elementos existem.
print(f'A tupla contém {len(numeros)} números.')

# 2. Verificar se o número 30 existe.
numero = 30
print(f'O número 30 existe: {numero in numeros}.')

# 3. Verificar se o número 100 existe.
numero = 100
print(f'O número 100 existe: {numero in numeros}.')

# 4. Contar quantas vezes o número 10 aparece.
numero = 10
print(f'O número 10 aparece {numeros.count(numero)} vezes.')

# 5. Encontrar a posição do número 50.
numero = 50
if numero in numeros:
    print(f'O número {numero} está na posição {numeros.index(numero)}.')
else:
    print(f'O número {numero} não existe na tupla.')

# 6. Criar uma nova tupla contendo os números 70 e 80, concatenando-a com a original.
nova_tupla = numeros + (70, 80)
print(f'Nova tupla: {nova_tupla}')
print(f'Tupla original: {numeros}')

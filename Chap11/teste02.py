# Trocando os valores entre as variáveis
a = 10
b = 20
print(f'a: {a}, b: {b}')
temporaria = a
a = b
b = temporaria
print(f'a: {a}, b: {b}')

# outra maneira de fazer é usando as tuplas
print('Outra maneira de fazer')
a = 10
b = 20
print(f'a: {a}, b: {b}')
a, b = b, a
print(f'a: {a}, b: {b}')
print('Essa operação é chamada de tuple assignment.')

def calcular(a, b):
    soma = a + b
    multiplicacao = a * b

    return soma, multiplicacao


soma, multiplicacao = calcular(10, 5)

print(f'Soma: {soma}')
print(f'Multiplicação: {multiplicacao}')

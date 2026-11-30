'''
Exercício 4 – Tupla e atribuição múltipla
Intermediário
Crie um programa com três variáveis:
a = 100
b = 200
c = 300

Seu objetivo é trocar os valores das variáveis, de modo que:
- a receba o valor de c.
- b receba o valor de a original.
- c receba o valor de b original.
Você deverá realizar a troca utilizando atribuição múltipla, sem criar uma variável temporária.
Resultado esperado:
a = 300
b = 100
c = 200
Dica: lembre-se do exemplo:
a, b = b, a
'''
a = 100
b = 200
c = 300

def mostrar_valores(titulo):
    print(f'\n{titulo}')
    print(f'a: {a}')
    print(f'b: {b}')
    print(f'c: {c}')

mostrar_valores('Valores originais')

b, c, a = a, b, c

mostrar_valores('Valores alterados')

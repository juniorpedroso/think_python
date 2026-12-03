''''
Nível 2 – Intermediário
Exercício 4 – Função com parâmetro opcional
Crie uma função chamada:

def mostrar_palavras(contador, quantidade=5):

Ela deverá:
1. Receber um dicionário de palavras e frequências.
2. Mostrar as cinco palavras mais frequentes por padrão.
3. Permitir que o usuário escolha quantas palavras deseja visualizar.

mostrar_palavras(contador)

mostrar_palavras(contador, 3)

mostrar_palavras(contador, 10)

'''
palavras = {
    'moto': 6,
    'royal enfield': 4,
    'preta': 2,
    'adventure': 1,
    'capacete': 5,
    'himalayan': 3,
    'estrada': 7
}

contador = sorted(
    palavras.items(),
    key = lambda x: x[1],
    reverse= True
)

def mostrar_palavras(contador, quantidade=5):
    print('-' * 30)
    for palavra in contador[:quantidade]:
        print(palavra[0])

mostrar_palavras(contador)

mostrar_palavras(contador, 3)

mostrar_palavras(contador, 10)

contador = {
    "himalayan": 3,
    "moto": 5,
    "royal": 2,
    "enfield": 4
}

def segundo_elemento(t):
    return t[1]


itens = sorted(
    contador.items(),
    key=segundo_elemento,
    reverse=True
)

for palavra, frequencia in itens:
    print(f'{palavra.capitalize()}: {frequencia}')

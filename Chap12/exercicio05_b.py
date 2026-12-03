
palavras_texto = {
    "himalayan": 5,
    "motocicleta": 3,
    "viagem": 4,
    "motocicletaa": 2,
    "estradaa": 1
}

palavras_validas = {
    "himalayan": 1,
    "motocicleta": 1,
    "viagem": 1,
    "estrada": 1
}

# Função para identificar palavras não válidas
def subtrair(texto, validas):

    diferente = {}

    for palavra, frequencia in texto.items():
        if palavra not in validas:
            diferente[palavra] = frequencia

    return diferente


# Exibindo o resultado
print('Palavras não válidas:')

resultado = subtrair(palavras_texto, palavras_validas)

for palavra, frequencia in resultado.items():
    print(f'{palavra}: {frequencia}')

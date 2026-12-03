def subtrair(d1, d2):

    resultado = {}

    for chave in d1:

        if chave not in d2:
            resultado[chave] = d1[chave]

    return resultado

palavras_texto = {
    "moto": 5,
    "himalayan": 3,
    "motocicleta": 2,
    "motocicletaaa": 1,
    "viagem": 4
}

palavras_validas = {
    "moto": 1,
    "himalayan": 1,
    "motocicleta": 1,
    "viagem": 1,
    "estrada": 1
}

diferenca = subtrair(palavras_texto, palavras_validas)

print(diferenca)

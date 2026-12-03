texto = "a himalayan é uma excelente motocicleta"

palavras = texto.split()

for i in range(len(palavras) - 1):

    bigrama = (palavras[i], palavras[i + 1])

    print(bigrama)
    
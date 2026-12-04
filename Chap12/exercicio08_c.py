import random

texto = """
a himalayan é uma excelente motocicleta
a himalayan é confortável para viagens
a himalayan possui um excelente motor
a interceptor é uma motocicleta potente
a interceptor possui um motor forte
a meteor é confortável para passeios
a meteor possui um motor econômico
"""

# 1. Transformar o texto em palavras
palavras = texto.split()

# 2. Criar o dicionário de trigramas
trigrama_map = {}

for i in range(len(palavras) - 2):
    
    primeira =  palavras[i]
    segunda =   palavras[i + 1]
    terceira =  palavras[i + 2]

    chave = (primeira, segunda)

    if chave not in trigrama_map:
        trigrama_map[chave] = [terceira]

    else:
        trigrama_map[chave].append(terceira)


# 3. Receber duas palavras iniciais
def recebe_palavra(trigramas):

    while True:
        primeira = input('Digite a primeira palavra: ').strip().lower()
        segunda = input('Digite a segunda palavra: ').strip().lower()

        chave = (primeira, segunda)

        if chave in trigramas:
            return chave

        print('Par de palavras não encontradas!')


# 4. Receber a quantidade de palavras
chave = recebe_palavra(trigrama_map)

qtd_palavras = int(input('Digite a quantidade de palavras: '))


# 5. Gerar a frase
print('\n<< FRASE ALEATÓRIA >>')

primeira, segunda = chave

print(primeira, segunda, end=' ')

for i in range(qtd_palavras - 2):

    sucessores = trigrama_map[chave]

    proxima = random.choice(sucessores)

    print(proxima, end=' ')

    # Atualizar as duas palavras anteriores
    chave = (segunda, proxima)

    primeira = segunda
    segunda = proxima

print()
print('-' * 30)

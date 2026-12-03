'''
Exercício 5 – Identificando possíveis erros de escrita
Crie dois dicionários, conforme abaixo

Crie uma função chamada subtrair() que identifique as palavras existentes no primeiro dicionário, mas ausentes no segundo.

Resultado esperado:
motocicletaa: 2
estradaa: 1

'''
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

# função para subtrair palavras não válidas do texto
def subtrair(texto, validas):
    # cria um dicionário vazio
    diferente = {}
    # loop entre as palavras do texto
    for palavra_t in texto.keys():
        # verifica se a palavra do texto está no dicionário de válidas
        if palavra_t not in validas:
            # se a palavra não estiver ela entra no dicionário diferente
            diferente[palavra_t] = texto[palavra_t]

    return diferente

print('Palavras não válidas:')
for palavra, frequencia in subtrair(palavras_texto, palavras_validas).items():
    print(f'{palavra}: {frequencia}')

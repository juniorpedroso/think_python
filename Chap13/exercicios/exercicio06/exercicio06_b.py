
import shelve

banco_dados = 'viagens'

destinos = [
    'Campos do Jordão',
    'Monte Verde',
    'Serra da Mantiqueira'
]

# Função para adicionar destinos
def adicionar_destino(banco, destino):

    with shelve.open(banco) as arq:

        # Verifica se a chave existe
        if 'cidades' not in arq:

            print('Criando lista de destinos...')
            arq['cidades'] = []

        # Recupera a lista atual
        destinos_atuais = arq['cidades']

        # Acrescenta o novo destino
        if isinstance(destino, list):
            destinos_atuais.extend(destino)
        else:
            destinos_atuais.append(destino)

        # Grava novamente no banco
        arq['cidades'] = destinos_atuais


# 1. Armazenar a lista inicial
adicionar_destino(banco_dados, destinos)


# 2. Recuperar a lista
print('\nLista de destinos original')

with shelve.open(banco_dados) as arq:
    print(arq['cidades'])


# 3. Acrescentar um novo destino
print('\nAcrescentando um novo destino')

adicionar_destino(banco_dados, 'Itai')


# 4, 5 e 6. Abrir novamente e verificar
print('\nLista de destinos atualizada')

with shelve.open(banco_dados) as arq:
    print(arq['cidades'])

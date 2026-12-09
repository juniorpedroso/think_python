'''
Exercício 6 – Atualizando listas armazenadas no banco
Objetivo: compreender a particularidade do shelve com estruturas mutáveis.

Crie um banco de dados chamado viagens.

Armazene uma lista contendo os destinos visitados:
destinos = [    'Campos do Jordão',    'Monte Verde',    'Serra da Mantiqueira']

Seu programa deverá:
1. Armazenar a lista no banco.
2. Recuperar a lista.
3. Acrescentar um novo destino.
4. Gravar novamente a lista modificada.
5. Fechar o banco.
6. Abrir novamente e verificar se o novo destino foi armazenado.
Desafio extra: crie uma função chamada adicionar_destino() que receba o banco e o nome do destino.

'''
import shelve

banco_dados = 'viagens'

destinos = ['Campos do Jordão', 'Monte Verde', 'Serra da Mantiqueira']

def adiciona_destinos(destino):

    with shelve.open(banco_dados) as arq:

        # se o banco de dados estiver vazio
        if not arq:
            print(f'Banco de dados vazio, adicionando {destino}')
            arq['cidades'] = destino

        # se o banco de dados não estiver vazio, acrescenta o destino
        else:
            # salva em uma lista os destinos atuais
            destinos_atuais = arq['cidades']
            # acrescenta o destino à lista
            destinos_atuais.append(destino)
            # grava a lista no banco de dados
            arq['cidades'] = destinos_atuais

# 1. Armazenar a lista no banco.
adiciona_destinos(destinos)

# 2. Recuperar a lista.
print('Lista de destinos original')
with shelve.open(banco_dados) as arq:
    print(arq['cidades'])

# 3. Acrescentar um novo destino.
# 4. Gravar novamente a lista modificada.
# 5. Fechar o banco.
print('Acrescentando um novo destino')
adiciona_destinos('Itai')

# 6. Abrir novamente e verificar se o novo destino foi armazenado.
with shelve.open(banco_dados) as arq:
    print(arq['cidades'])

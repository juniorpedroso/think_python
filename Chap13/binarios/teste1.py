foto1 = 'foto1.jpeg'
foto2 = 'foto2.jpeg'
foto3 = 'foto3.jpeg'

def mesmo_conteudo(caminho1, caminho2):
    with open(caminho1, 'rb') as arquivo:
        dados1 = arquivo.read()

    with open(caminho2, 'rb') as arquivo:
        dados2 = arquivo.read()

    return dados1 == dados2

print(f'Testando arquivos {foto1} e {foto2}')
if mesmo_conteudo(foto1, foto2):
    print('Arquivos iguais.')
else:
    print('Arquivos diferentes.')

print(f'Testando arquivos {foto1} e {foto3}')
if mesmo_conteudo(foto1, foto3):
    print('Arquivos iguais.')
else:
    print('Arquivos diferentes.')


# with open(foto1, 'rb') as arquivo:
#     dados1 = arquivo.read()

# with open(foto2, 'rb') as arquivo:
#     dados2 = arquivo.read()

# with open(foto3, 'rb') as arquivo:
#     dados3 = arquivo.read()

# print(f'Testando arquivos {foto1} e {foto2}')
# if dados1 == dados2:
#     print('Arquivos iguais!')
# else:
#     print('Arquivos diferentes!')

# print('-' * 35)
# print(f'Testando arquivos {foto1} e {foto3}')
# if dados1 == dados3:
#     print('Arquivos iguais!')
# else:
#     print('Arquivos diferentes!')

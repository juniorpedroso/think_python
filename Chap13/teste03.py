import os

arquivo = input('Digite o nome do arquivo: ')

# verifica se o arquivo existe
if os.path.exists(arquivo):
    print(f'Arquivo {arquivo} encontrado.')
else:
    print(f'Arquivo {arquivo} não encontrado.')
    
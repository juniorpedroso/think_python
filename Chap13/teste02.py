import os

arquivos = os.listdir()

for arquivo in arquivos:
    print(arquivo)

# coloca o path de um arquivo em uma variável
direct_12 = r'D:\DocsHD\MeusProjetos\Think\chap12'

# busca os arquivos do diretório
arquivos_12 = os.listdir(direct_12)
print('-' * 30)
print(f'Arquivos do diretório: {direct_12}')
for arquivo in arquivos_12:
    print(arquivo)

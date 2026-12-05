import os

pasta = 'dados'
arquivo = 'motocicletas.txt'

caminho = os.path.join(pasta, arquivo)

print(caminho)

pasta_atual = os.getcwd()

caminho_atual = os.path.join(pasta_atual, arquivo)

print(caminho_atual)


import os

def walk(pasta):
    for nome in os.listdir(pasta):

        caminho = os.path.join(pasta, nome)

        if os.path.isfile(caminho):
            print(caminho)

        elif os.path.isdir(caminho):
            walk(caminho)

walk('binarios')

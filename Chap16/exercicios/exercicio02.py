'''
Exercício 2 – Criando objetos dentro de objetos

Objetivo: praticar composição de objetos.
Crie duas classes:

Classe Ponto:
- Coordenada X.
- Coordenada Y.
Classe Garagem:
- Nome.
- Endereço representado por um objeto Ponto.
Crie uma garagem utilizando um objeto Ponto como atributo.

Exemplo:
endereco = Ponto(100, 200)

garagem = Garagem('Minha Garagem', endereco)

Crie um método para apresentar as informações da garagem.
'''

class Ponto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Garagem:
    def __init__(self,nome, endereco):
        self.nome = nome
        self.endereco = endereco

    def __str__(self):
        return (
            f'Nome: {self.nome}\n'
            f'Endereço: ({self.endereco.x}, {self.endereco.y})'
            )

endereco = Ponto(100,200)

garagem = Garagem('Minha garagem', endereco)

print(garagem)

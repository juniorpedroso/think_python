'''
Exercício 7 – Desafio final: Gerenciador de objetos
Avançado

Objetivo: reunir os conceitos do capítulo 16.

Crie um programa com três classes:
1. Ponto.
2. Garagem.
3. Moto.
Requisitos:

Classe Ponto
- Coordenadas X e Y.
- Método para modificar a posição.
- Método para retornar uma nova posição sem modificar o objeto original.
Classe Garagem
- Nome.
- Localização representada por um objeto Ponto.
- Lista de motocicletas.
Classe Moto
- Modelo.
- Ano.
- Quilometragem.
- Lista de acessórios.

O programa deverá:
1. Criar uma garagem.
2. Cadastrar pelo menos três motocicletas.
3. Apresentar todas as motocicletas.
4. Criar uma cópia profunda de uma motocicleta.
5. Modificar os acessórios da cópia sem alterar a original.
6. Criar uma segunda garagem com uma cópia independente da localização.
7. Demonstrar a diferença entre == e is.
Não é necessário criar um menu nesta etapa. Concentre-se nas classes e no relacionamento entre os objetos.
'''
from copy import deepcopy

class Ponto:
    """ Classe Ponto """
    # Atributos da Instância
    def __init__(self, coord_x, coord_y):
        self.coord_x = coord_x
        self.coord_y = coord_y

    # Métodos da Instância

    def __str__(self):
        return f'Coordenada X: {self.coord_x} | Coordenada Y: {self.coord_y}'


    # Método para modificar posição
    def modifica_posicao(self, novo_x, novo_y):
        if novo_x is None or novo_y is None:
            print('Novo valor não pode ser vazio')
        elif novo_x == self.coord_x and novo_y == self.coord_y:
            print('Novos valores iguais aos anteriores')
        else:
            self.coord_x = novo_x
            self.coord_y = novo_y

    # Método para retornar uma cópia do ponto com nova posicão
    def novo_ponto(self, novo_x, novo_y):
        novo_ponto = deepcopy(self)
        novo_ponto.coord_x = novo_x
        novo_ponto.coord_y = novo_y
        return novo_ponto
    
        
# class Garagem:
#     """ Classe Garagem """
#     # Atributos da Instância
#     def __init__(self, nome, localizacao, lista_motocicletas):
#         self.nome = nome
#         self.localizacao = localizacao
#         self.lista_motocicletas = lista_motocicletas

#     def __str__(self):
#         return (
#                 f'\nNome da Garagem: {self.nome}'
#                 f'\nEndereco: {self.localizacao}'
#                 f'\nMootocicletas: {self.lista_motocicletas}'
#         )


class Garagem:
    """Classe Garagem"""

    def __init__(self, nome, localizacao, lista_motocicletas):
        self.nome = nome
        self.localizacao = localizacao
        self.lista_motocicletas = lista_motocicletas

    def __str__(self):

        motos = ''

        for moto in self.lista_motocicletas:
            motos += f'\n - {moto}'

        return (
            f'\nNome da Garagem: {self.nome}'
            f'\nEndereço: {self.localizacao}'
            f'\nMotocicletas: {motos}'
        )



class Moto:
    """ Classe Moto """
    # Atributos da Instância
    def __init__(self, modelo, ano, quilometragem, lista_acessorios):
        self.modelo = modelo
        self.ano = ano
        self.quilometragem = quilometragem
        self.lista_acessorios = lista_acessorios

    # Métodos da Instância
    def __str__(self):
        return (
            f'{self.modelo}, {self.ano}, {self.quilometragem} km'
            f'\nAcessórios: {self.lista_acessorios}\n'
        )


# Criando um Ponto, endereço da garagem
endereco_garagem = Ponto(10, 20)

# Criando 3 motos
moto1 = Moto('Interceptor', 2021, 12000, ['alforges laterais', 'protetor de motor'])
moto2 = Moto('Classic', 2023, 9000, ['sissy bar', 'GPS'])
moto3 = Moto('Super Meteor', 2025, 5000, ['wind shield', 'faróis auxiliares'])

# Inserindo as motos em uma lista
lista_motos = [moto1, moto2, moto3]

# Criando uma Garagem
minha_garagem = Garagem('Abrão Reze', endereco_garagem, lista_motos)

for moto in minha_garagem.lista_motocicletas:
    print(moto)

# Criando uma cópia produnfa de moto1
moto4 = deepcopy(moto1)
moto4.lista_acessorios = ['protetor de mãos', 'bauleto traseiro']

# Mostrando as duas motos, a original e a cópia
print(f'moto1: {moto1}')
print(f'moto4: {moto4}')

# Criando uma cópia profunda de minha_garagem
nova_garagem = deepcopy(minha_garagem)
nova_garagem.localizacao.modifica_posicao(50,80)

# Imprimindo a garagem original
print('\nGaragem Original')
print(minha_garagem)

# Imprimindo a nova garagem
print('\nNova Garagem')
print(nova_garagem)

print('Demonstrando as diferenças')
print(f'nova_garagem == minha_garagem: {nova_garagem == minha_garagem}')
print(f'nova_garagem is minha_garagem: {nova_garagem is minha_garagem}')

'''
Exercício 6 – Depuração de objetos
Objetivo: utilizar ferramentas de investigação.

Crie uma classe Moto e um objeto contendo:
modelo = 'Himalayan'
ano = 2026
cilindrada = 450
quilometragem = 1500
cor = 'Azul'

Depois, utilize:
1. type() para descobrir o tipo do objeto.
2. isinstance() para verificar se pertence à classe Moto.
3. hasattr() para verificar se existe o atributo cor.
4. hasattr() para verificar se existe o atributo preco.
5. vars() para apresentar todos os atributos.
Desafio adicional: crie uma função que receba um objeto e verifique se ele possui os atributos modelo, ano e cilindrada.
'''
class Moto:
    """ Classe Moto
     Para criar um objeto use:
      variavel = Moto(modelo, ano, cilindrada, quilometragem, cor) """

    # Atributos da instância
    def __init__(self, modelo, ano, cilindrada, quilometragem, cor):
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem
        self.cor = cor

def verificar_moto(objeto):

    if (hasattr(objeto, 'modelo')
        and hasattr(objeto, 'ano')
        and hasattr(objeto, 'cilindrada')):

        return True

    else:
        return False

moto1 = Moto('Himalayan', 2026, 450, 1500, 'azul')

print(f'type de moto1: {type(moto1)}')
print(f'isinstance de moto1: {isinstance(moto1, Moto)}')
print(f"hasattr de cor: {hasattr(moto1, 'cor')}")
print(f"hasattr de preco: {hasattr(moto1, 'preco')}")
print(f'Todos os atributos: {vars(moto1)}')

print(f'O objeto moto1 possui os atributos modelo, ano e cilindrada: {verificar_moto(moto1)}')

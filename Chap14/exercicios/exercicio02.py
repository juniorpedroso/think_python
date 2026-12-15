'''
Exercício 2 – Objetos como parâmetros
Objetivo: passar objetos para funções.

Utilize a classe Moto do exercício anterior.

Crie uma função chamada:
def apresentar_moto(moto):

A função deverá receber um objeto e apresentar:
- Modelo.
- Ano.
- Cilindrada.
Depois, chame a função três vezes, passando uma motocicleta diferente em cada chamada.

Desafio adicional: crie uma função que receba uma motocicleta e retorne uma frase contendo o modelo e o ano.
'''

class Moto:
    ''' Criação de uma classe chamada Moto '''

moto1 = Moto()
moto1.modelo = 'Himalayan'
moto1.ano = 2026
moto1.cilindrada = 450

moto2 = Moto()
moto2.modelo = 'Interceptor'
moto2.ano = 2025
moto2.cilindrada = 650

moto3 = Moto()
moto3.modelo = 'Meteor'
moto3.ano = 2020
moto3.cilindrada = 350



def apresentar_moto(moto):
    print(f'Modelo: {moto.modelo}')
    print(f'Ano: {moto.ano}')
    print(f'Cilindrada: {moto.cilindrada} cc\n')

def principal_moto(moto):
    print(f'Modelo: {moto.modelo} Ano: {moto.ano}')

apresentar_moto(moto1)
apresentar_moto(moto2)
apresentar_moto(moto3)

principal_moto(moto1)
principal_moto(moto2)
principal_moto(moto3)

'''
Exercício 6 – Polimorfismo
Avançado

Objetivo: praticar o uso de métodos com o mesmo nome em classes diferentes.

Crie três classes:
- Moto.
- Carro.
- Caminhao.
Cada classe deverá possuir um método chamado:

apresentar_veiculo()

Cada método deverá apresentar uma mensagem diferente.
Depois, crie uma lista contendo objetos das três classes.
Utilize um for para percorrer a lista e chamar o método apresentar_veiculo() de cada objeto.
O programa deverá funcionar sem precisar verificar manualmente o tipo de cada objeto.
'''
class Moto:
    """ Classe Moto """
    def __init__(self, modelo, ano, quilometragem):
        self.modelo = modelo
        self.ano = ano
        self.quilometragem = quilometragem 

    def apresentar_veiculo(self):
        print('\nCadastro de motocicleta')
        print(f'Modelo: {self.modelo}')
        print(f'Ano: {self.ano}')
        print(f'Quilometragem: {self.quilometragem}\n')


class Carro:
    """ Classe Carro """
    def __init__(self, modelo, motor, cor):
        self.modelo = modelo
        self.motor = motor
        self.cor = cor
    
    def apresentar_veiculo(self):
        print('\nCadastro de Carro')
        print(f'Modelo: {self.modelo}')
        print(f'Motor: {self.motor}')
        print(f'Cor: {self.cor}\n')


class Caminhao:
    """ Classe Caminhao """
    def __init__(self, modelo, carroceria):
        self.modelo = modelo
        self.carroceria = carroceria
    
    def apresentar_veiculo(self):
        print('\nCadastro de Caminhão')
        print(f'Modelo: {self.modelo}')
        print(f'Carroceria: {self.carroceria}\n')

moto = Moto('Interceptor', 2021, 15000)
carro = Carro('Compass', '1.5 T', 'prata')
caminhao = Caminhao('Hilux', 'cabine dupla')

veiculos = [moto, carro, caminhao]

for veiculo in veiculos:
    veiculo.apresentar_veiculo()

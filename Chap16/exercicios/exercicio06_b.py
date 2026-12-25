class Moto:
    """ Classe Moto """
    def __init__(self, modelo, ano, quilometragem):
        self.modelo = modelo
        self.ano = ano
        self.quilometragem = quilometragem 

    def apresentar_veiculo(self):
        return (
            f'\nCadastro de motocicleta\n'
            f'Modelo: {self.modelo}\n'
            f'Ano: {self.ano}\n'
            f'Quilometragem: {self.quilometragem}\n'
        )
        

class Carro:
    """ Classe Carro """
    def __init__(self, modelo, motor, cor):
        self.modelo = modelo
        self.motor = motor
        self.cor = cor
    
    def apresentar_veiculo(self):
        return (
            f'\nCadastro de Carro\n'
            f'Modelo: {self.modelo}\n'
            f'Motor: {self.motor}\n'
            f'Cor: {self.cor}\n'
        )
    

class Caminhao:
    """ Classe Caminhao """
    def __init__(self, modelo, carroceria):
        self.modelo = modelo
        self.carroceria = carroceria
    
    def apresentar_veiculo(self):
        return (
            f'\nCadastro de Caminhão\n'
            f'Modelo: {self.modelo}\n'
            f'Carroceria: {self.carroceria}\n'
        )
        

moto = Moto('Interceptor', 2021, 15000)
carro = Carro('Compass', '1.5 T', 'prata')
caminhao = Caminhao('Hilux', 'cabine dupla')

veiculos = [moto, carro, caminhao]

for veiculo in veiculos:
    print(veiculo.apresentar_veiculo())

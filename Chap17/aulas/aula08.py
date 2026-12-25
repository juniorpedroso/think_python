class Veiculo:
    
    def __init__(self):
        pass
    

class Carro(Veiculo):

    def __init__(self):
        super().__init__()

    def apresentar(self):
        print('Este é um automóvel')

class Moto(Veiculo):
    def apresentar(self):
        print('Esta é uma motocicleta.')

def apresentar_veiculo(veiculo):
        veiculo.apresentar()


veiculos = [
    Carro(),
    Moto()
]

for veiculo in veiculos:
    apresentar_veiculo(veiculo)

    
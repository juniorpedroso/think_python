# Criando a classe pai
class Veiculo:

    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def apresentar(self):
        print(f'Marca: {self.marca}')
        print(f'Modelo: {self.modelo}')
        print(f'Ano: {self.ano}')

veiculo1 = Veiculo(
    'Royal Enfield',
    'Himalayan',
    2026
)

veiculo1.apresentar()

# Criando a classe filha
class Moto(Veiculo):
    pass

moto1 = Moto(
    'Royal Enfield',
    'Himalayan 450',
    2026
)

moto1.apresentar()

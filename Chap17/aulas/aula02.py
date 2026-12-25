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


class Moto(Veiculo):

    def __init__(self, marca, modelo, ano, cilindrada):
        
        # Atributos da Classe pai
        super().__init__(marca, modelo, ano)

        # Novos atributos
        self.cilindrada = cilindrada

    def apresentar_moto(self):
        print(f'Motocicleta: {self.modelo}')
        print(f'Cilindrada: {self.cilindrada} cc')

moto1 = Moto(
    'Royal Enfield',
    'Himalayan 450',
    2026,
    450
)

moto1.apresentar()
moto1.apresentar_moto()


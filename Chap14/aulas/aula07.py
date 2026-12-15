class Moto:
    # Atributos
    def __init__(self, modelo, ano):
        self.modelo = modelo
        self.ano = ano

    # Métodos
    def apresentar(self):
        print(f'Modelo: {self.modelo} Ano: {self.ano}')


""" Herança (Inheritance) """

class MotoEletrica(Moto):

    def __init__(self, modelo, ano, bateria):
        super().__init__(modelo, ano)

        self.bateria = bateria

    def apresentar_ele(self):
        print(f'Modelo: {self.modelo} Ano: {self.ano} Bateria: {self.bateria}')

moto = Moto('Interceptor', 2025)

motoe = MotoEletrica('EletricMoto', 2026, 80)

moto.apresentar()

motoe.apresentar_ele()

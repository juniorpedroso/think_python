'''
DELEGAÇÃO DE MÉTODOS
'''

class Garagem:

    def __init__(self, nome):
        self.nome = nome
        self.motocicletas = []

    def adicionar_moto(self, moto):
        self.motocicletas.append(moto)

    def listar_motos(self):
        for moto in self.motocicletas:
            moto.apresentar()

class Moto:

    def __init__(self, modelo, ano):
        self.modelo = modelo
        self.ano = ano

    def apresentar(self):
        print(
            f'{self.modelo}, {self.ano}'
        )

moto1 = Moto('Hunter', 2020)
moto2 = Moto('Himalayan', 2026)
moto3 = Moto('Classic', 2022)
moto4 = Moto('Tiger 800', 2016)
lista = [moto1, moto2, moto3, moto4]

minha_garagem = Garagem('Pedroso Motos')

for moto in lista:
    minha_garagem.adicionar_moto(moto)

minha_garagem.listar_motos()


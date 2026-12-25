'''
SPECIALIZATION
'''
class Moto:

    def __init__(self, modelo, cilindrada):
        self.modelo = modelo
        self.cilindrada = cilindrada

    def apresentar(self):
        print(f'Modelo: {self.modelo}')
        print(f'Cilindrada: {self.cilindrada} cc')

class MotoViagem(Moto):

    def __init__(self, modelo, cilindrada, autonomia):
        super().__init__(modelo, cilindrada)
        self.autonomia = autonomia

    def apresentar_autonomia(self):
        print(f'Autonomia: {self.autonomia} km')

moto1 = MotoViagem(
    'Himalayan 450',
    450,
    400
)

moto1.apresentar()
moto1.apresentar_autonomia()

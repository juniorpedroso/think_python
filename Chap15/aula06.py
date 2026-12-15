'''
Alguns métodos especiais importantes:
Método	Operação
__init__()	Inicialização do objeto
__str__()	Representação textual
__add__()	Operador +
__sub__()	Operador -
__eq__()	Comparação ==
__lt__()	Comparação <
__gt__()	Comparação >
'''

class Moto:

    def __init__(self, modelo, quilometragem):
        self.modelo = modelo
        self.quilometragem = quilometragem

    def __add__(self, outra_moto):
        return self.quilometragem + outra_moto.quilometragem


moto1 = Moto('Himalayan', 15000)
moto2 = Moto('Interceptor', 12000)

total = moto1 + moto2

print(f'Quilometragem total: {total} km')

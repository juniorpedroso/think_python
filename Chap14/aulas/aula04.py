from copy import copy


class Moto:
    """Representa uma motocicleta."""


moto1 = Moto()
moto1.modelo = 'Himalayan'
moto1.quilometragem = 1500

moto2 = copy(moto1)

moto2.quilometragem = 2500

print(moto1.quilometragem)
print(moto2.quilometragem)

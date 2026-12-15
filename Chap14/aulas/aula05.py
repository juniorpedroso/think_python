from copy import copy

class Moto:
    """Representa uma motocicleta."""

moto1 = Moto()
moto1.modelo = 'Himalayan'
moto1.quilometragem = 1500

def calcular_nova_km(moto, quantidade):
    nova_moto = copy(moto)

    nova_moto.quilometragem += quantidade

    return nova_moto

moto2 = calcular_nova_km(moto1, 500)

print(moto1.quilometragem)
print(moto2.quilometragem)



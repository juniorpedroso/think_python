class Moto:

    def __init__(self, modelo, quilometragem):
        self.modelo = modelo
        self.quilometragem = quilometragem

    def tem_mais_km(self, outra_moto):
        return self.quilometragem > outra_moto.quilometragem


moto1 = Moto('Himalayan', 15000)
moto2 = Moto('Interceptor', 12000)

print(moto1.tem_mais_km(moto2))

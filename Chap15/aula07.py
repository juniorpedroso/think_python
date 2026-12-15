class Moto:

    def __init__(self, modelo, quilometragem):
        self.modelo = modelo
        self.quilometragem = quilometragem

    def validar(self):

        assert self.quilometragem >= 0, 'Quilometragem inválida'

        return True

moto1 = Moto('Himalayan', -100)

moto1.validar()

class Moto:

    def apresentar(self):
        print(self.modelo)

    @staticmethod
    def categoria():
        return 'Motocicleta'


moto1 = Moto()
moto1.modelo = 'Himalayan'

moto1.apresentar()

print(Moto.categoria())

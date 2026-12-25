'''
Utilizando __eq__()
Podemos definir quando dois objetos devem ser considerados equivalentes.
'''

class Moto:

    def __init__(self, modelo, ano):
        self.modelo = modelo
        self.ano = ano

    def __eq__(self, outra_moto):
        return (
            self.modelo == outra_moto.modelo
            and self.ano == outra_moto.ano
        )


moto1 = Moto('Himalayan', 2026)
moto2 = Moto('Himalayan', 2026)

print(moto1 == moto2)
print(moto1 is moto2)

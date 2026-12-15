class Moto:

    def __init__(self, modelo, ano=2026, cilindrada=450):
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada

    def __str__(self):
        return f'{self.modelo} - Ano {self.ano} - Cilindrada: {self.cilindrada} cc'

moto1 = Moto('Himalayan')

moto2 = Moto('Interceptor', 2025, 650)

moto3 = Moto('Meteor', cilindrada=350)

print(moto1)
print(moto2)
print(moto3)
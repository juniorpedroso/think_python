class Moto:

    categoria = 'Motocicleta'

    def __init__(self, modelo, ano):
        self.modelo = modelo
        self.ano = ano

moto1 = Moto('Himalayan 450', 2026)
moto2 = Moto('Interceptor 650', 2025)

print(moto1.categoria)
print(moto2.categoria)
print(Moto.categoria)

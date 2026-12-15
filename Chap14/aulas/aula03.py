class Moto:
    """Representa uma motocicleta."""


def criar_moto(modelo, ano, cilindrada):
    moto = Moto()

    moto.modelo = modelo
    moto.ano = ano
    moto.cilindrada = cilindrada

    return moto


moto1 = criar_moto('Himalayan', 2026, 450)

print(moto1.modelo)
print(moto1.ano)
print(moto1.cilindrada)

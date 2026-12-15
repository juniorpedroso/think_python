class Moto:
    """Representa uma motocicleta."""


moto1 = Moto()

moto1.modelo = 'Himalayan'
moto1.ano = 2026
moto1.cilindrada = 450


def apresentar_moto(moto):
    print(f'Modelo: {moto.modelo}')
    print(f'Ano: {moto.ano}')
    print(f'Cilindrada: {moto.cilindrada} cc')


apresentar_moto(moto1)

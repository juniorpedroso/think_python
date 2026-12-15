
class Moto:

    def __init__(self, modelo, ano, quilometragem):

        self.modelo = modelo
        self.ano = ano
        self.quilometragem = quilometragem

    # Compara a quilometragem
    def tem_mais_km(self, outra_moto):
        return self.quilometragem > outra_moto.quilometragem

    # Compara o ano de fabricação
    def mais_nova(self, outra_moto):
        return self.ano > outra_moto.ano

    # Identifica a moto com maior quilometragem
    def mais_km_venc(self, outra_moto):

        if self.tem_mais_km(outra_moto):
            print(f'{self.modelo} possui maior quilometragem.')

        elif outra_moto.tem_mais_km(self):
            print(f'{outra_moto.modelo} possui maior quilometragem.')

        else:
            print('As duas motocicletas possuem a mesma quilometragem.')


# Criando os objetos
moto1 = Moto('Himalayan', 2026, 3600)
moto2 = Moto('Interceptor', 2025, 6000)
moto3 = Moto('Classic', 2021, 15000)


# Comparações
print(
    f'{moto1.modelo} tem mais km que {moto2.modelo}: '
    f'{moto1.tem_mais_km(moto2)}'
)

print(
    f'{moto2.modelo} é mais nova que {moto3.modelo}: '
    f'{moto2.mais_nova(moto3)}'
)

# Identificando a vencedora
moto1.mais_km_venc(moto3)

'''
Sobrescrever e ainda aproveitar o método original
Às vezes, queremos modificar um método sem perder seu comportamento original.

Podemos utilizar super() novamente:
'''
class Veiculo:

    def apresentar(self):
        print(
            f'Informações gerais do veículo.'
        )


class Moto(Veiculo):

    def apresentar(self):
        super().apresentar()
        print (
            f'Informações específicas da motocicleta.'
        )

veiculo1 = Veiculo()
moto1 = Moto()

veiculo1.apresentar()
moto1.apresentar()

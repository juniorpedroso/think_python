'''
Exercício 6 – Sobrecarga de operadores
Avançado
Objetivo: compreender o funcionamento de __add__().

Crie uma classe Moto contendo:
- Modelo.
- Quilometragem.
Implemente o método especial:

__add__(self, outra_moto)

Ele deverá somar a quilometragem das duas motocicletas e retornar o resultado.

Exemplo:

moto1 = Moto('Himalayan', 15000)
moto2 = Moto('Interceptor', 12000)

total = moto1 + moto2

print(total)

Resultado:
27000

Desafio adicional: implemente também o método __sub__() para calcular a diferença entre as quilometragens.
'''
class Moto:
    """ Classe Moto """
    # Atributos da Instância
    def __init__(self, modelo, quilometragem):
        self.modelo = modelo
        self.quilometragem = quilometragem

    # Métodos da Instância
    def __add__(self, outra_moto):

        if not isinstance(outra_moto, Moto):
            return NotImplemented

        return self.quilometragem + outra_moto.quilometragem

    def __sub__(self, outra_moto):
        if not isinstance(outra_moto, Moto):
            return NotImplemented

        return self.quilometragem - outra_moto.quilometragem


moto1 = Moto('Himalayan', 15000)
moto2 = Moto('Interceptor', 12000)

total_soma = moto1 + moto2
total_sub = moto1 - moto2

print(total_soma)
print(total_sub)

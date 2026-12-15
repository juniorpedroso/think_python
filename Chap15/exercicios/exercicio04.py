'''
Exercício 4 – Comparando objetos
Intermediário
Objetivo: comparar atributos de diferentes objetos.

Crie uma classe Moto contendo:
- Modelo.
- Ano.
- Quilometragem.
Implemente os seguintes métodos:

tem_mais_km(self, outra_moto)
Deverá retornar True se a primeira motocicleta possuir mais quilometragem que a segunda.

mais_nova(self, outra_moto)
Deverá retornar True se a primeira motocicleta possuir ano de fabricação mais recente.

Crie três objetos e faça as comparações.
Desafio adicional: crie um método que identifique qual das duas motocicletas possui maior quilometragem e apresente o modelo vencedor.
'''
class Moto:

    def __init__(self, modelo, ano, quilometragem):

        # Atributos da instância
        self.modelo = modelo
        self.ano = ano
        self.quilometragem = quilometragem

    # Métodos da instância
    def tem_mais_km(self, outra_moto):
        return self.quilometragem > outra_moto.quilometragem

    def mais_nova(self, outra_moto):
        return self.ano > outra_moto.ano

    def mais_km_venc(self, outra_moto):
        if self.tem_mais_km(outra_moto):
            venc = self.modelo
        else:
            venc = outra_moto.modelo
        print(f'Entre {self.modelo} e {outra_moto.modelo} o modelo vencedor que tem mais km é {venc}')

moto1 = Moto('Himalayan', 2026, 3600)
moto2 = Moto('Interceptor', 2025, 6000)
moto3 = Moto('Classic', 2021, 15000)

print(f'{moto1.modelo} {moto1.quilometragem} km tem mais km que {moto2.modelo} {moto2.quilometragem} km: {moto1.tem_mais_km(moto2)}')
print(f'{moto2.modelo} {moto2.ano} é mais nova que {moto3.modelo} {moto3.ano}: {moto2.mais_nova(moto3)}')
moto1.mais_km_venc(moto3)

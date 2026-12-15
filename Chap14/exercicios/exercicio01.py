'''
Exercício 1 – Criando uma classe
Objetivo: compreender classes, objetos e atributos.

Crie uma classe chamada Moto.

Depois:
1. Crie três objetos: moto1, moto2 e moto3.
2. Cadastre os atributos manualmente em cada objeto.
3. Utilize os seguintes dados:

Modelo	Ano	Cilindrada
Himalayan	2026	450
Interceptor	2025	650
Meteor	2025	350

4. Apresente os dados das três motocicletas utilizando print().

Não utilize __init__() ainda. Queremos praticar a criação de atributos diretamente nos objetos.
'''
class Moto:
    """ Representa uma motocicleta"""

moto1 = Moto()
moto1.modelo = 'Himalayan'
moto1.ano = 2026
moto1.cilindrada = 450

moto2 = Moto()
moto2.modelo = 'Interceptor'
moto2.ano = 2025
moto2.cilindrada = 650

moto3 = Moto()
moto3.modelo = 'Meteor'
moto3.ano = 2025
moto3.cilindrada = 350


# Apresentando os dados

print('-' * 45)

for moto in [moto1, moto2, moto3]:
    print(f'Modelo: {moto.modelo} Ano: {moto.ano} Cilindrada: {moto.cilindrada}')

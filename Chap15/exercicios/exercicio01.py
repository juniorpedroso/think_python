'''
Exercício 1 – Transformando funções em métodos
Básico
Objetivo: compreender a diferença entre funções independentes e métodos.

Crie uma classe chamada Moto.

A classe deverá possuir os seguintes atributos:
- Modelo.
- Ano.
- Cilindrada.
- Quilometragem.

Crie um método chamado:
apresentar_moto()

Esse método deverá apresentar todas as informações da motocicleta.

Depois:
1. Crie três objetos.
2. Cadastre os dados de cada motocicleta.
3. Chame o método apresentar_moto() para cada objeto.
Utilize os seguintes dados:
Modelo	Ano	Cilindrada	Quilometragem
Himalayan	2026	450	1500
Interceptor	2025	650	3500
Meteor	2025	350	2500

Desafio adicional: crie uma função independente que receba uma motocicleta como parâmetro e apresente o modelo. Compare essa função com o método da classe.
'''
class Moto:
    """ Classe Moto """
    # Atributos da instância
    def __init__(self, modelo, ano, cilindrada, quilometragem):
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem

    # Métodos da instância
    def apresentar_moto(self):
        print('Método da instância')
        print(f'Modelo: {self.modelo}')
        print(f'Ano: {self.ano}')
        print(f'Cilindrada: {self.cilindrada} cc')
        print(f'Quilometragem: {self.quilometragem} km')
        print('=' * 35)

def mostra_moto(moto):
    print('Função independente')
    print(f'Modelo: {moto.modelo}')
    print('=' * 35)

moto1 = Moto('Himalayan', 2026, 450, 1500)
moto2 = Moto('Interceptor', 2025, 650, 3500)
moto3 = Moto('Meteor', 2025, 350, 2500)

motos = [moto1, moto2, moto3]

# Chamando o método da classe
print('\n--- MÉTODOS DA CLASSE ---')

for moto in motos:
    moto.apresentar_moto()

# Chamando a função independente
print('\n--- FUNÇÕES INDEPENDENTES ---')
for moto in motos:
     mostra_moto(moto)


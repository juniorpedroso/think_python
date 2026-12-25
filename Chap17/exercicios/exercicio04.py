'''
Exercício 4 – Variáveis de classe
Intermediário
Objetivo: compreender a diferença entre atributos de classe e atributos de instância.

Crie uma classe Moto com a variável de classe:

categoria = 'Motocicleta'

O construtor deverá receber:
- Modelo.
- Ano.
- Cilindrada.

moto1 = Moto('Himalayan', 2026, 450)
moto2 = Moto('Interceptor', 2025, 650)
moto3 = Moto('Meteor', 2025, 350)

Implemente um método para apresentar os dados.

Depois:
1. Mostre a variável categoria de cada objeto.
2. Mostre a variável utilizando a própria classe.
3. Modifique Moto.categoria.
4. Verifique o resultado nos três objetos.
Pergunta: qual é a diferença entre modificar Moto.categoria e modificar moto1.categoria?
'''
class Moto:

    # Variável da classe
    categoria = 'Motocicleta'

    # Atributos da Instância
    def __init__(self, modelo, ano, cilindrada):
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada

    # Métodos
    def apresentar(self):
        print(
            f'\nCategoria: {self.categoria}'
            f'\nModelo: {self.modelo}'
            f'\nAno: {self.ano}'
            f'\nCilindrada: {self.cilindrada} cc'
        )
        print('=' * 40)


# Criando 3 objetos
moto1 = Moto('Himalayan', 2026, 450)
moto2 = Moto('Interceptor', 2025, 650)
moto3 = Moto('Meteor', 2025, 350)

motos = [moto1, moto2, moto3]

def mostra_motos(motos):
    for moto in motos:
        moto.apresentar()

mostra_motos(motos)

print('\nAlteração da categoria\n')
Moto.categoria = 'Royal Enfield'

mostra_motos(motos)

print('\nAlteração da categoria de moto1')
moto1.categoria = 'Indiana'

mostra_motos(motos)

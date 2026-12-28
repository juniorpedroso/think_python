'''
Exercício 8
Desafio final: Sistema de gerenciamento de veículos
Avançado
Objetivo: desenvolver um pequeno sistema utilizando herança e polimorfismo.

Crie as seguintes classes:
1. Veiculo.
2. Moto.
3. Carro.
4. Caminhao.
5. Garagem.
Requisitos
Veiculo
- Marca.
- Modelo.
- Ano.
- Método apresentar().
Moto
- Herda de Veiculo.
- Cilindrada.
- Quilometragem.
- Método atualizar_km().

Carro
- Herda de Veiculo.
- Quantidade de portas.
Caminhao
- Herda de Veiculo.
- Capacidade de carga.
Garagem
- Nome.
- Lista de veículos.
- Método para adicionar veículos.
- Método para remover veículos.
- Método para listar todos os veículos.
- Método para contar quantos veículos existem.
- Método para apresentar os veículos utilizando polimorfismo.
Crie objetos das três categorias e cadastre-os na garagem.

O sistema deverá conseguir apresentar corretamente cada veículo, respeitando os métodos específicos de cada classe.

'''
# CLASSE PAI
class Veiculo:

    # Atributos da Instância
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    # Métodos da Instância

    def apresentar(self):
        print (
            f'Marca: {self.marca}, '
            f'Modelo: {self.modelo}, '
            f'Ano: {self.ano}'
        )

# CLASSE FILHA
class Moto(Veiculo):

    def __init__(self, marca, modelo, ano, cilindrada, quilometragem):
        super().__init__(marca, modelo, ano)
        # Atributos da Classe Filha
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem


    def apresentar(self):
        print('Motocicleta')
        super().apresentar()
        print(
            f'Cilindrada: {self.cilindrada} cc, '
            f'Quilometragem: {self.quilometragem} km'
        )
    

    def atualizar_km(self, novo_km):
 
         if not isinstance(novo_km, (int, float)) or isinstance(novo_km, bool):
             print('Informe uma quilometragem numérica válida.')
 
         elif novo_km < 0:
             print('A quilometragem não pode ser negativa.')
 
         elif novo_km < self.quilometragem:
             print('Quilometragem menor que a anterior, não atualizado.')
 
         else:
             self.quilometragem = novo_km
             print('Quilometragem atualizada!')
        
        
class Carro(Veiculo):

    def __init__(self, marca, modelo, ano, qtd_portas):
        super().__init__(marca, modelo, ano)
        # Atributos da Classe Filha
        self.qtd_portas = qtd_portas

    def apresentar(self):
        print('Carro')
        super().apresentar()
        print(
            f'Quantidade de portas: {self.qtd_portas}'
        )


class Caminhao(Veiculo):

    def __init__(self, marca, modelo, ano, capac_carga):
        super().__init__(marca, modelo, ano)
        # Atributos da Classe Filha
        self.capac_carga = capac_carga

    def apresentar(self):
        print('Caminhão')
        super().apresentar()
        print(
            f'Capacidade de carga: {self.capac_carga} kg'
        )


class Garagem:
    
    def __init__(self, nome, lista_veiculos=None):
        # Atributos da Instância
        self.nome = nome
        self.lista_veiculos = (
            [] if lista_veiculos is None else lista_veiculos.copy()
        )

    def adicionar_veiculos(self, novo_veiculo):

        if isinstance(novo_veiculo, Veiculo):
            self.lista_veiculos.append(novo_veiculo)
        else:
            print('Objeto inválido!')


    def remover_veiculos(self, indice):

        if 0 <= indice < len(self.lista_veiculos):
            removido = self.lista_veiculos.pop(indice)
            print(f'{removido.modelo} removido da garagem.')
        else:
            print('Índice inválido!')



    def listar_veiculos(self):
        print('<< LISTA DE VEICULOS >>')

        # Informa se a lista está vazia
        if not self.lista_veiculos:
            print('Nenhum veículo cadastrado.')
            return

        for i, veiculo in enumerate(self.lista_veiculos):
            print(f'Veículo nr {i + 1}')
            veiculo.apresentar()
        print('=' * 40)


    def qtd_veiculos(self):
        print('<< QUANTIDADE DE VEÍCULOS >>')
        print(f'Esta garagem está com {len(self.lista_veiculos)} veículos')



moto1 = Moto('Royal Enfield', 'Himalayan 450', 2026, 450, 6500)
moto2 = Moto('Triumph', 'Tiger 900', 2024, 900, 8000)
moto3 = Moto('BMW', 'GS1250', 2022, 1250, 15000)

lista_motos = [moto1, moto2, moto3]

carro1 = Carro('Fiat', 'Mobi', 2018, 4)
carro2 = Carro('Peugeot', '208', 2021, 4)
carro3 = Carro('Toyota', 'Corolla', 2014, 4)

lista_carros = [carro1, carro2, carro3]

caminhao1 = Caminhao('Toyota', 'Hilux', 2018, 1000)
caminhao2 = Caminhao('Ram', '3500', 2024, 1599)
caminhao3 = Caminhao('Ford', 'Ranger', 2020, 1014)

lista_caminhao = [caminhao1, caminhao2, caminhao3]

minha_garagem = Garagem('Pedroso Veículos', lista_motos)

for carro in lista_carros:
    minha_garagem.adicionar_veiculos(carro)
print('\nLista de Carros adicionada')

for caminhao in lista_caminhao:
    minha_garagem.adicionar_veiculos(caminhao)
print('\nLista de Caminhao adicionada')


minha_garagem.listar_veiculos()

minha_garagem.qtd_veiculos()

print('Removendo o primeiro veículo')
minha_garagem.remover_veiculos(0)
minha_garagem.listar_veiculos()

minha_garagem.qtd_veiculos()

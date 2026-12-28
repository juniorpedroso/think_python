'''
Exercício 7
Herança, composição e delegação
Avançado
Objetivo: combinar os conceitos dos capítulos anteriores.

Crie três classes:

Classe Veiculo
- Marca.
- Modelo.
- Ano.
- Método apresentar().
Classe Moto
- Herda de Veiculo.
- Cilindrada.
- Quilometragem.
- Método atualizar_km().
Classe Garagem
- Nome.
- Endereço representado por um objeto Ponto.
- Lista de motocicletas.

Implemente os métodos:
adicionar_moto(moto)
remover_moto(modelo)
listar_motos()

O método listar_motos() deverá delegar a apresentação dos dados ao método apresentar() de cada motocicleta.
Crie uma garagem e cadastre pelo menos três motocicletas.
Desafio adicional: implemente um método para calcular a quilometragem média das motocicletas cadastradas.
'''

class Ponto:

    def __init__(self, coord_x, coord_y):
        self.coord_x = coord_x
        self.coord_y = coord_y

    def __str__(self):
        return f'({self.coord_x}, {self.coord_y})'
    

class Veiculo:

    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def apresentar(self):
        print(
            f'Marca: {self.marca}, '
            f'Modelo: {self.modelo}, '
            f'Ano: {self.ano}'
        )

class Moto(Veiculo):

    def __init__(self, marca, modelo, ano, cilindrada, quilometragem):
        super().__init__(marca, modelo, ano)

        # Atributos da Classe Filha
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem

    # Métodos da Instância

    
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


    def apresentar(self):
        super().apresentar()
        print(
            f'Cilindrada: {self.cilindrada} cc, '
            f'Quilometragem: {self.quilometragem}'
            )

class Garagem:
    
    def __init__(self, nome, endereco, lista_motocicletas=None):
        # Atributos da Instância
        self.nome = nome
        self.endereco = endereco
        self.lista_motocicletas = (
            [] if lista_motocicletas is None else lista_motocicletas.copy()
        )

    # Método da Instância para adicionar moto
    def adicionar_moto(self, moto):
        self.lista_motocicletas.append(moto)

    
    # Método da Instância para Buscar Moto
    def buscar_moto(self, modelo_busca):
        for moto in self.lista_motocicletas:
            if modelo_busca == moto.modelo:
                return moto
        
        print('Modelo não cadastrado')
        return None
    

    # Método da Instância para remover moto
    def remover_moto(self, modelo_exclui):

        # Usa o Método de busca da própria classe
        moto_exclui = self.buscar_moto(modelo_exclui)

        if moto_exclui is None:
            return

        # Apresenta a moto para confirmar a exclusão
        moto_exclui.apresentar()

        # Solicita a confirmação da exclusão
        confirma = input('Deseja excluir esta moto? S/N: ').strip().lower()

        if confirma == 's':
           # Remove a motocicleta
            self.lista_motocicletas.remove(moto_exclui)
            print('Moto removida!\n')
        else:
            print('Moto não foi removida.\n')


    # Método da Instância para listar motos
    def listar_motos(self):
        print(f'\nLista de Motos')
        # Informa se a lista está vazia
        if not self.lista_motocicletas:
            print('Nenhuma motocicleta cadastrada.')
            return

        for moto in self.lista_motocicletas:
            moto.apresentar()
        print('=' * 40)

    # Método para apresentar a quilometragem média das motos
    def quilometragem_media(self):

        total_motos = len(self.lista_motocicletas)

        if total_motos == 0:
            print('Não existem motocicletas cadastradas.')
            return

        km_total = sum(
            moto.quilometragem for moto in self.lista_motocicletas
        )

        media = km_total / total_motos

        print(f'Quilometragem média do estoque: {media:.1f} km')


moto1= Moto('Royal Enfield', 'Himalayan', 2026, 450, 6000)
moto2= Moto('BMW', 'GS1250', 2024, 1250, 25000)
moto3= Moto('Harley Davidson', 'Fat Boy', 2016, 1600, 9000)

meu_endereco = Ponto(200, 500)

minha_garagem = Garagem('Motos Pedroso', meu_endereco)

minha_garagem.adicionar_moto(moto1)
minha_garagem.adicionar_moto(moto2)
minha_garagem.adicionar_moto(moto3)

minha_garagem.listar_motos()

print('\nAlterando a quilometragem da moto3')
moto_para_alterar_km = minha_garagem.buscar_moto('Fat Boy')
moto_para_alterar_km.atualizar_km(13000)
moto_para_alterar_km.apresentar()
print('=' * 40)


minha_garagem.remover_moto('Himalayan')

minha_garagem.listar_motos()

minha_garagem.quilometragem_media()

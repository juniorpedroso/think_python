
class Moto:
    """Classe Moto"""

    def __init__(self, modelo, ano, cilindrada, quilometragem):
        self.modelo = modelo
        self.ano = ano
        self.cilindrada = cilindrada
        self.quilometragem = quilometragem

    def validar_moto(self):
        if self.modelo.strip() == '':
            return False

        if self.ano <= 0:
            return False

        if self.cilindrada <= 0:
            return False

        if self.quilometragem < 0:
            return False

        return True

    def atualizar_km(self, nova_km):
        if nova_km < self.quilometragem:
            print(
                f'Nova quilometragem {nova_km} km é menor '
                f'que a atual {self.quilometragem} km. '
                'Informação não atualizada.'
            )
            return False

        self.quilometragem = nova_km
        print(f'Quilometragem atualizada para {self.quilometragem} km.')
        return True

    def verificar_com_assert(self):
        assert self.modelo.strip() != '', 'Modelo não pode estar vazio'
        assert self.ano > 0, 'Ano inválido'
        assert self.cilindrada > 0, 'Cilindrada inválida'
        assert self.quilometragem >= 0, 'Quilometragem inválida'

        return True


# Criando objetos
moto1 = Moto('Himalayan', 2026, 450, 3560)
moto2 = Moto('Hunter', -1, 350, 9000)
moto3 = Moto('', 2021, 450, 14000)

# Testando validar_moto()
print('VALIDAÇÃO DAS MOTOCICLETAS')
print('-' * 40)

for moto in [moto1, moto2, moto3]:
    if moto.validar_moto():
        print(f'{moto.modelo}: Moto válida!')
    else:
        print(f'{moto.modelo or "Modelo vazio"}: Moto inválida!')

# Testando atualizar_km()
print('\nATUALIZAÇÃO DE QUILOMETRAGEM')
print('-' * 40)

moto1.atualizar_km(3000)
moto1.atualizar_km(4000)

# Testando assert
print('\nVERIFICAÇÃO COM ASSERT')
print('-' * 40)

for moto in [moto1, moto2, moto3]:
    try:
        moto.verificar_com_assert()
        print(f'{moto.modelo}: Verificações aprovadas!')

    except AssertionError as erro:
        print(f'{moto.modelo or "Modelo vazio"}: {erro}')

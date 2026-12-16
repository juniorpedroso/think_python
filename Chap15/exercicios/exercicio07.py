'''
Exercício 7 – Validação de objetos e assert
Avançado
Objetivo: praticar invariantes e depuração.

Crie uma classe Moto contendo:
- Modelo.
- Ano.
- Cilindrada.
- Quilometragem.
Crie um método chamado:

validar_moto()

Ele deverá verificar:
1. O modelo não pode estar vazio.
2. O ano deve ser maior que zero.
3. A cilindrada deve ser maior que zero.
4. A quilometragem não pode ser negativa.

Utilize if e return para fazer as verificações.
Depois, crie outro método chamado:

verificar_com_assert()

Utilize assert para verificar pelo menos duas condições.
Teste com objetos válidos e inválidos.

Desafio adicional: modifique o método atualizar_km() para impedir que a quilometragem diminua.
'''
class Moto:
    """ Classe Moto """
    def __init__(self, modelo, ano , cilindrada, quilometragem, ):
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
        if self.quilometragem > nova_km:
            print(f'Nova quilometragem {nova_km}km é menor que a atual {self.quilometragem}km.'
                  'Informação não atualizada.')
        
        self.quilometragem = nova_km
        print(f'Quilometragem atualizada para {self.quilometragem} km.')
        return True


    def verificar_com_assert(self):
        assert self.modelo.strip() != '', 'Modelo não pode estar vazio'
        assert self.ano > 0, 'Ano inválido'
        assert self.cilindrada > 0, 'Cilindrada deve ser maior que zero'
        assert self.quilometragem >= 0, 'Quilometragem não pode ser negativa'

        return True
    

moto1 = Moto('Himalayan', 2026, 450, 3560)
moto2 = Moto('Hunter', -1, 350, 9000)
moto3 = Moto('', 2021, 450, 14000)

print(f'Validando moto1 com validar_moto: {moto1.validar_moto()}')
print(f'Validando moto2 com validar_moto: {moto2.validar_moto()}')
print(f'Validando moto3 com validar_moto: {moto3.validar_moto()}')
print('-' * 40)

moto1.atualizar_km(3000)

print(f'Validando moto1 com verificar_com_assert: {moto1.verificar_com_assert()}')
print(f'Validando moto2 com verificar_com_assert: {moto2.verificar_com_assert()}')

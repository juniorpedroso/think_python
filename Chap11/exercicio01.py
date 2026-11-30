'''
Exercício 1 – Criando tuplas
Fácil
Crie um programa que armazene informações de uma motocicleta em uma tupla.

Sua tupla deverá conter:
- Fabricante.
- Modelo.
- Ano de fabricação.
- Cilindrada.
- Capacidade do tanque.
Depois, imprima cada informação separadamente.

Resultado esperado (exemplo):
Fabricante: Royal Enfield
Modelo: Himalayan 450
Ano: 2026
Cilindrada: 450
Tanque: 17 litros


Dica: utilize índices para acessar cada elemento.
'''
dados = ('Fabricante', 'Modelo', 'Ano', 'Cilindrada', 'Tanque')
motocicleta = ()

def input_numero(mensagem, minimo=0, maximo=None):
    """Função auxiliar para validar entrada numérica"""
    while True:
        try:
            valor = int(input(mensagem))
            if valor < minimo:
                print(f'❌ Valor deve ser maior ou igual a {minimo}!')
                continue
            if maximo and valor > maximo:
                print(f'❌ Valor deve ser menor ou igual a {maximo}!')
                continue
            return valor
        except ValueError:
            print('❌ Digite um número válido!')


fabricante = input('Digite o fabricante da motocicleta: ')
modelo = input('Digite o modelo da motocicleta: ')
ano = input_numero('Digite o ano da motocicleta: ', 1900, 2030)
cilindrada = input_numero('Digite a cilindrada da motocicleta: ', 50, 2000)
tanque = input_numero('Digite a capacidade do tanque da motocicleta: ', 10, 35)

motocicleta = (fabricante, modelo, ano, cilindrada, tanque)

for i in range(len(motocicleta)):
    if dados[i] == 'Tanque':
        print(f'{dados[i]}: {motocicleta[i]} litros')
    else:
        print(f'{dados[i]}: {motocicleta[i]}')
        
'''
Exercício 2 – Gravando informações em arquivos
Objetivo: praticar open(), write() e f-strings.

Crie um programa que solicite ao usuário as seguintes informações:
- Modelo da motocicleta.
- Ano de fabricação.
- Cilindrada.
- Quilometragem.
- Cor.
Grave todas as informações em um arquivo chamado minha_moto.txt.

O arquivo deverá apresentar este formato:

CADASTRO DE MOTOCICLETA

Modelo: Himalayan 450
Ano: 2026
Cilindrada: 450 cc
Quilometragem: 3500 km
Cor: Preta

Desafio extra: utilize with open() para gravar os dados.
'''
print('-' * 35)
modelo = input('Digite o modelo da motocicleta: ')
ano = input('Digite o ano da motocicleta: ')
cilindrada = input('Digite a cilindrada da motocicleta: ')
quilometragem = input('Digite a quilometragem da motocicleta: ')
cor = input('Digite a cor da motocicleta: ')

with open('minha_moto.txt', 'w') as arq:
    arq.write('CADASTRO DE MOTOCICLETA\n\n')
    arq.write(f'Modelo: {modelo}\n')
    arq.write(f'Ano: {ano}\n')
    arq.write(f'Cilindrada: {cilindrada} cc\n')
    arq.write(f'Quilometragem: {quilometragem} km\n')
    arq.write(f'Cor: {cor}\n')

with open('minha_moto.txt', 'r') as arq:
    conteudo = arq.read()

print(conteudo)


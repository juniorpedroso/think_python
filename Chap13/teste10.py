modelo = 'Inteceptor'
ano = 2025
cilindrada = 650
quilometragem = 6000

with open('motocicleta.txt', 'w') as arquivo:
    arquivo.write(f'Modelo: {modelo}\n')
    arquivo.write(f'Ano: {ano}\n')
    arquivo.write(f'Cilindrada: {cilindrada} cc\n')

with open('motocicleta.txt', 'r') as arquivo:
    conteudo = arquivo.read()
print('Primeiro conteudo')
print(conteudo)
print('-' * 30)

with open('motocicleta.txt', 'a') as arquivo:
    arquivo.write(f'Quilometragem: {quilometragem} Km\n')


with open('motocicleta.txt', 'r') as arquivo:
    conteudo = arquivo.read()
print('Segundo conteudo')
print(conteudo)
print('-' * 30)

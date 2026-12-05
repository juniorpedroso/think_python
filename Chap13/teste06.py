
modelo = 'Himalayan'
ano = 2026
cilindrada = 450

arquivo = open('motocicleta.txt', 'w')

arquivo.write(f'Modelo: {modelo}\n')
arquivo.write(f'Ano: {ano}\n')
arquivo.write(f'Cilindrada: {cilindrada} cc\n')

arquivo.close()

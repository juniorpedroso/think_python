'''
Exercício 1 – Trabalhando com diretórios
Objetivo: praticar o módulo os.

Crie um programa que:
1. Apresente o diretório atual.
2. Liste todos os arquivos e pastas existentes.
3. Verifique se existe um arquivo chamado motocicletas.txt.
4. Informe se o caminho corresponde a um arquivo ou diretório.
5. Crie uma pasta chamada dados_motos, caso ela ainda não exista.
Dica: utilize:
- os.getcwd()
- os.listdir()
- os.path.exists()
- os.path.isfile()
- os.makedirs()
'''
import os

# apresente o diretório atual
diretorio = os.getcwd()
print(f'O diretório atual é {diretorio}')

# lista os arquivos e pastas
arquivos = os.listdir()
print('Lista de arquivos')
for arquivo in arquivos:
    print(arquivo)

# verifica se o arquivo existe
arq_para_busca = 'exercicio01.py'  #'motocicletas.txt'
if os.path.exists(arq_para_busca):
    print(f'Arquivo {arq_para_busca} encontrado')
else:
    print(f'Arquivo {arq_para_busca} não encontrado')

# verifica se o caminho é um arquivo ou uma pasta
caminho =  'exercicio01.py'  #'dados_motos' 
if os.path.isfile(caminho):
    print(f'O caminho {caminho} é um arquivo')
elif os.path.isdir(caminho):    
    print(f'O caminho {caminho} é uma pasta')
else:
    print(f'O caminho {caminho} não existe')

# crie uma pasta chamada dados_motos, se não existir
pasta_a_criar = 'dados_motos'
if not os.path.exists(pasta_a_criar):
    os.mkdir(pasta_a_criar)
    print(f'Pasta {pasta_a_criar} foi criada')
else:
    print(f'Pasta {pasta_a_criar} já existe')


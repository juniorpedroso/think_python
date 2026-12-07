'''
Exercício 4 – Serialização com YAML
Objetivo: praticar dicionários e arquivos YAML.

Crie um dicionário chamado config conforme abaixo.

Seu programa deverá:
1. Gravar o dicionário em um arquivo config.yaml.
2. Abrir novamente o arquivo.
3. Recuperar as informações utilizando yaml.safe_load().
4. Apresentar os modelos cadastrados.
5. Apresentar o ano de referência.

Desafio extra: permita que o usuário altere o ano de referência e grave novamente o arquivo YAML.
'''
import yaml

# Função auxiliar para validar entrada numérica
def input_numero(mensagem, minimo=0, maximo=None):
    """Função auxiliar para validar entrada numérica"""
    while True:
        try:
            valor = int(input(mensagem))

            if valor < minimo:
                print(f'❌ Valor deve ser maior ou igual a {minimo}!')
                continue

            if maximo is not None and valor > maximo:
                print(f'❌ Valor deve ser menor ou igual a {maximo}!')
                continue
            
            return valor
        
        except ValueError:
            print('❌ Digite um número válido!')

nome_arquivo = 'config.yaml'

config = {
    'marca': 'Royal Enfield',
    'modelos': ['Himalayan', 'Interceptor', 'Meteor'],
    'ano_referencia': 2026,
    'pasta_dados': 'dados_motos'
}


# Gravando as configurações no arquivo YAML
with open(nome_arquivo, 'w', encoding='utf-8') as arq:
    yaml.dump(config, arq, allow_unicode=True)


# Lendo as configurações do arquivo
with open(nome_arquivo, 'r', encoding='utf-8') as arq:
    configuracoes = yaml.safe_load(arq)


# Apresentando os dados
print('\n--- CONFIGURAÇÕES ATUAIS ---')
print(f'Modelos: {configuracoes['modelos']}')
print(f'Ano de referência:: {configuracoes['ano_referencia']}')

# Solicitando novo ano
novo_ano = input_numero(
    '\nDigite o novo ano de referência: ',
    1930,
    2030
)


# Atualizando o dicionário recuperado do arquivo
config['ano_referencia'] = novo_ano


# Gravando as alterações no arquivo
with open(nome_arquivo, 'w', encoding='utf-8') as arq:
    yaml.dump(config, arq, allow_unicode=True)


# abre o arquivo com os dados atualizados
with open(nome_arquivo, 'r', encoding='utf-8') as arq:
    configuracoes = yaml.safe_load(arq)


# Apresentando os dados atualizados
print('\n--- CONFIGURAÇÕES ATUALIZADAS ---')
print(f"Marca: {configuracoes['marca']}")
print(f"Modelos: {configuracoes['modelos']}")
print(f"Ano de referência: {configuracoes['ano_referencia']}")
print(f"Pasta de dados: {configuracoes['pasta_dados']}")

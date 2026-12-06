import yaml

config = {
    'pasta_dados': 'dados',
    'pasta_fotos': 'fotos',
    'extensoes': ['jpg', 'jpeg', 'png']
}

with open('config.yaml', 'w', encoding='utf-8') as arquivo:
    yaml.dump(config, arquivo, allow_unicode=True)


with open('config.yaml', 'r', encoding='utf-8') as arquivo:
    configuracoes = yaml.safe_load(arquivo)

print(configuracoes)

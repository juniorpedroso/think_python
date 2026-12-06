import shelve

himalayan = {
    'modelo': 'Himalayan 450',
    'ano': 2026,
    'cilindrada': 450,
    'quilometragem': 3542
}
interceptor = {
    'modelo': 'Interceptor 650',
    'ano': 2025,
    'cilindrada': 650,
    'quilometragem': 6000
}
sportster = {
    'modelo': 'Sportster 883r',
    'ano': 2010,
    'cilindrada': 883,
    'quilometragem': 8000
}

with shelve.open(r'dados\motocicletas') as db:
    for moto in db.values():
        print(f'Modelo: {moto['modelo']}')
        print(f'Ano: {moto['ano']}')
        print(f'cilindrada: {moto['cilindrada']} cc')
        print(f'quilometragem: {moto['quilometragem']}')
        print('-' * 30)

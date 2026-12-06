import shelve

with shelve.open(r'dados\motocicletas') as db:
    db['moto1'] = 'Himalayan 450'
    db['moto2'] = 'Interceptor 650'

    for chave, valor in db.items():
        print(chave, valor)


import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from dolls.models import Collection, Doll

collections = [
    {'name': 'Вдохновение (Core)', 'slug': 'core', 'description': 'Оригинальные куклы Monster High'},
    {'name': 'Бугимен (Boogeyman)', 'slug': 'boogeyman', 'description': 'Тёмная коллекция с мистическими образами'},
    {'name': 'Студия кошмаров (Nightmare Studio)', 'slug': 'nightmare-studio', 'description': 'Куклы в стилистике хоррор'},
    {'name': 'Сладкие кошмары (Sweet Nightmares)', 'slug': 'sweet-nightmares', 'description': 'Сочетание милого и страшного'},
]

for col_data in collections:
    collection, created = Collection.objects.get_or_create(
        slug=col_data['slug'],
        defaults={'name': col_data['name'], 'description': col_data['description']}
    )
    if created:
        print(f'Добавлена коллекция: {collection.name}')

dolls_data = [
    {'name': 'Draculaura', 'slug': 'draculaura', 'collection': 'core', 'price': 2999, 'in_stock': True, 'description': 'Дочь Дракулы'},
    {'name': 'Clawdeen Wolf', 'slug': 'clawdeen-wolf', 'collection': 'core', 'price': 2899, 'in_stock': True, 'description': 'Дочь оборотня'},
    {'name': 'Frankie Stein', 'slug': 'frankie-stein', 'collection': 'core', 'price': 2799, 'in_stock': True, 'description': 'Дочь Франкенштейна'},
    {'name': 'Lagoona Blue', 'slug': 'lagoona-blue', 'collection': 'core', 'price': 2999, 'in_stock': True, 'description': 'Морская нимфа'},
    {'name': 'Spectra Vondergeist', 'slug': 'spectra', 'collection': 'boogeyman', 'price': 3499, 'in_stock': True, 'description': 'Привидение'},
    {'name': 'Twyla', 'slug': 'twyla', 'collection': 'boogeyman', 'price': 3299, 'in_stock': True, 'description': 'Дочь Песочного человека'},
    {'name': 'Robecca Steam', 'slug': 'robecca', 'collection': 'nightmare-studio', 'price': 3999, 'in_stock': True, 'description': 'Механическая кукла'},
    {'name': 'Venus McFlytrap', 'slug': 'venus', 'collection': 'sweet-nightmares', 'price': 3199, 'in_stock': True, 'description': 'Дочь растения'},
]

for doll_data in dolls_data:
    collection = Collection.objects.get(slug=doll_data['collection'])
    doll, created = Doll.objects.get_or_create(
        slug=doll_data['slug'],
        defaults={
            'name': doll_data['name'],
            'collection': collection,
            'price': doll_data['price'],
            'in_stock': doll_data['in_stock'],
            'description': doll_data['description'],
        }
    )
    if created:
        print(f'Добавлена кукла: {doll.name} ({doll.collection.name}) - {doll.price}₽')

print(f'\nГотово! Добавлено коллекций: {Collection.objects.count()}, кукол: {Doll.objects.count()}')
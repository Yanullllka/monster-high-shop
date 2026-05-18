import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from dolls.models import Doll
from django.core.files import File

MEDIA_PATH = 'C:/django/monster_shop/media/dolls/'

photos = {
    'draculaura': 'draculaura.jpg',
    'clawdeen-wolf': 'clawdin.jpg',
    'frankie-stein': 'frankie.jpg',
    'lagoona-blue': 'lagoona.jpg',
    'spectra': 'spectra.jpg',
    'twyla': 'twila.jpg',
    'robecca': 'rebeca.jpg',
    'venus': 'venera.jpg',
}

for slug, filename in photos.items():
    try:
        doll = Doll.objects.get(slug=slug)
        file_path = os.path.join(MEDIA_PATH, filename)
        
        if os.path.exists(file_path):
            with open(file_path, 'rb') as f:
                doll.image.save(filename, File(f), save=True)
            print(f'{doll.name} — фото добавлено')
        else:
            print(f'Файл {filename} не найден')
    except Doll.DoesNotExist:
        print(f'Кукла {slug} не найдена')

print('\nЗавершено!')
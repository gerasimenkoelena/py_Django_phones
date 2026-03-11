import csv

from django.core.management.base import BaseCommand
from phones.models import Phone
from django.utils.text import slugify


class Command(BaseCommand):
    help = 'Import phones from CSV file'
    
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            # Создаём новый объект Phone
            new_phone = Phone(
                name=phone['name'],
                price=int(phone['price'].replace(' ', '')),
                image=phone['image'],
                release_date=phone['release_date'],
                lte_exists=phone['lte_exists'].strip().lower() == 'true',
                slug=slugify(phone['name'])
            )
            new_phone.save()
            
            self.stdout.write(f'Импортирован телефон: {new_phone.name}')
        
        self.stdout.write(self.style.SUCCESS('Все телефоны успешно импортированы!'))
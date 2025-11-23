import csv
from datetime import datetime

from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            # TODO: Добавьте сохранение модели
            release_date = datetime.strptime(phone['release_date'], '%Y-%m-%d').date()
            lte_exists = phone['lte_exists'].strip().lower() in ['true', '1', 'да', 'yes']
            phone_date = Phone(name=phone['name'],
                               price=float(phone['price']),
                               image=phone['image'],
                               release_date=release_date,
                               lte_exists=lte_exists)
            phone_date.save()
        self.stdout.write(self.style.SUCCESS('Данные успешно загружены'))

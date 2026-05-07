from django.contrib.auth.models import User
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Создает администратора Admin / KorokNET'

    def handle(self, *args, **options):
        user, created = User.objects.get_or_create(username='Admin')
        user.is_staff = True
        user.is_superuser = True
        user.set_password('KorokNET')
        user.save()
        if created:
            self.stdout.write(self.style.SUCCESS('Администратор создан: Admin / KorokNET'))
        else:
            self.stdout.write(self.style.SUCCESS('Пароль администратора обновлен: Admin / KorokNET'))

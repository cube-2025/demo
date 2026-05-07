from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField('ФИО', max_length=150)
    phone = models.CharField('Телефон', max_length=16)

    def __str__(self):
        return self.full_name


class CourseApplication(models.Model):
    STATUS_NEW = 'Новая'
    STATUS_STUDY = 'Идет обучение'
    STATUS_DONE = 'Обучение завершено'

    STATUS_CHOICES = [
        (STATUS_NEW, STATUS_NEW),
        (STATUS_STUDY, STATUS_STUDY),
        (STATUS_DONE, STATUS_DONE),
    ]

    PAY_CASH = 'Наличными'
    PAY_PHONE = 'Переводом по номеру телефона'

    PAYMENT_CHOICES = [
        (PAY_CASH, PAY_CASH),
        (PAY_PHONE, PAY_PHONE),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    course_name = models.CharField('Наименование курса', max_length=200)
    start_date = models.CharField('Желаемая дата начала обучения', max_length=20)
    payment_method = models.CharField('Способ оплаты', max_length=40, choices=PAYMENT_CHOICES)
    status = models.CharField('Статус', max_length=30, choices=STATUS_CHOICES, default=STATUS_NEW)
    created_at = models.DateTimeField('Дата заявки', auto_now_add=True)

    def __str__(self):
        return f'{self.course_name} — {self.user.username}'


class Review(models.Model):
    application = models.OneToOneField(CourseApplication, on_delete=models.CASCADE, verbose_name='Заявка')
    text = models.TextField('Отзыв')
    created_at = models.DateTimeField('Дата отзыва', auto_now_add=True)

    def __str__(self):
        return f'Отзыв к заявке #{self.application_id}'

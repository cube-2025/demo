# Корочки.есть — простой Django-сайт

Сделано без Bootstrap и без сложных конструкций: обычный Django, SQLite, шаблоны, формы, модели.

## Запуск

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py create_admin
python manage.py runserver
```

Открыть сайт: `http://127.0.0.1:8000/`

Администратор:

- логин: `Admin`
- пароль: `KorokNET`

## Что есть

- регистрация пользователя;
- авторизация;
- просмотр своих заявок;
- создание заявки на обучение;
- отзыв после статуса `Обучение завершено`;
- простая панель администратора `/manager/`;
- смена статусов: `Новая`, `Идет обучение`, `Обучение завершено`.

## Структура

- `courses/models.py` — таблицы профиля, заявки и отзыва;
- `courses/forms.py` — формы и валидация;
- `courses/views.py` — обработчики страниц;
- `courses/templates/courses/` — HTML;
- `courses/static/courses/style.css` — обычный CSS без Bootstrap.

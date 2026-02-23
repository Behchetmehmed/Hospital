Hospital Management System
Описание

Приложение за управление на пациенти, лекари и прегледи, разработено с Django. Поддържа CRUD операции, навигация между страниците и динамично съдържание.

Технологии

Django

PostgreSQL

Bootstrap 5 (локално)

Python 3.11+

Структура

patients/, doctor/, appointments/ → модели, форми, views, urls

templates/ → html файлове с base.html и 404.html

static/ → css и js файлове (Bootstrap локално)

Инсталация

Клонирай: git clone <YOUR_REPO>

Виртуална среда: python -m venv venv + активирай

Инсталирай зависимости: pip install -r requirements.txt

Настрой PostgreSQL в settings.py

Миграции: python manage.py makemigrations && python manage.py migrate

Стартирай: python manage.py runserver → http://127.0.0.1:8000/

Функционалности

Patients: списък, добавяне, детайли, редакция, изтриване

Doctors: списък, добавяне, детайли, редакция, изтриване

Appointments: списък, добавяне, детайли, редакция, изтриване

Custom 404 страница и навигационно меню

Автор

Бехчет Мехмед

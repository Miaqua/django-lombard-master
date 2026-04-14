# Создать виртуальное окружение
python -m venv venv

# Активировать его
venv\Scripts\activate

# Установить Django
pip install django

# Применить миграции (создать таблицы)
python manage.py migrate

# Заполнить тестовыми данными
python fill_data.py

# Создать суперпользователя (для входа в админку)
python manage.py createsuperuser
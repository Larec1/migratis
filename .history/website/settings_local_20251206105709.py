# Локальные настройки базы данных
# Этот файл не должен попадать в git (добавьте в .gitignore)

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'netology_orm_migrations',
        'HOST': '127.0.0.1',
        'PORT': '5432',
        'USER': 'postgres',  # Замените на ваше имя пользователя PostgreSQL
        'PASSWORD': '57863',  # Укажите ваш пароль PostgreSQL
        'OPTIONS': {
            'client_encoding': 'UTF8',
        },
    }
}

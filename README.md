# library_management_api (API для управления библиотекой)

## Описание
API для управления библиотекой с системой аутентификации, управления книгами, авторами и отслеживания выдачи книг

## Технологический стек
- **Backend**: Django + Django REST Framework
- **База данных**: PostgreSQL
- **Аутентификация**: JWT-токены
- **Документация**: OpenAPI (drf-yasg)
- **Контейнеризация**: Docker + Docker Compose
- **Линтинг**: flake8 (PEP8)

## Установка (локальная разработка):
1. Клонируйте репозиторий:
`git clone <git@github.com:dj3747/library_management_api.git>`
2. Установите зависимости Poetry:
 `poetry install`
3. Создайте файл `.env` по примеру `.env.example`
4. Настройте подключение к `PostgreSQL` в `.env`
5. Выполните миграции: `python manage.py migrate`
6. Создайте суперпользователя: `python manage.py createsuperuser`
7. Запустите сервер разработки: `python manage.py runserver`

## Запуск через Docker-Compose
1. Клонируйте репозиторий
2. Создайте файл `.env` (скопируйте из `.env.example`)
3. Соберите и запустите контейнеры: `docker-compose up --build -d`
4. Выполните миграции: `docker-compose exec web python manage.py migrate`
5. Создайте суперпользователя: `docker-compose exec web python manage.py createsuperuser`
6. Соберите статические файлы: `docker-compose exec web python manage.py collectstatic --noinput`
7. Приложение доступно по адресу: http://localhost:8000
8. Просмотр логов: `docker-compose logs -f web`
9. Остановка: `docker-compose down`

Документация API: http://localhost:8000/swagger/

## Функциональные возможности
1. Аутентификация:
- JWT-токены для доступа к API
- Регистрация новых пользователей
2. Управление книгами:
- CRUD операции с книгами
- Фильтрация по названию, автору, жанру
3. Система выдачи:
- Отслеживание выданных книг
- История выдач для пользователей
- Статусы возврата книг
4. Безопасность:
- Разграничение прав доступа
- Валидация данных

## Тестирование
Для тестирования API используйте Postman

## Лицензия:
Проект распространяется под [лицензией MIT](LICENSE)
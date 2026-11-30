# Yatube API

REST API для публикаций, групп и комментариев. Все запросы к ресурсам требуют
токен. Изменять и удалять публикации и комментарии может только их автор.
Группы доступны через API только для чтения.

## Запуск

Проект использует версии зависимостей из учебного шаблона и Python 3.10.

```bash
python3.10 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python yatube_api/manage.py migrate
python yatube_api/manage.py createsuperuser
python yatube_api/manage.py runserver
```

Получение токена: `POST /api/v1/api-token-auth/` с полями `username` и `password`.
В следующих запросах передавайте заголовок `Authorization: Token <токен>`.

| Адрес | Методы |
| --- | --- |
| `/api/v1/posts/` | GET, POST |
| `/api/v1/posts/{id}/` | GET, PUT, PATCH, DELETE |
| `/api/v1/groups/` | GET |
| `/api/v1/groups/{id}/` | GET |
| `/api/v1/posts/{post_id}/comments/` | GET, POST |
| `/api/v1/posts/{post_id}/comments/{id}/` | GET, PUT, PATCH, DELETE |

Поля `author` и `post` у комментария определяются по текущему пользователю
и адресу запроса. Их нельзя подменить через тело запроса.

## Проверка

```bash
python -m pytest
python yatube_api/manage.py check
```

Учебный проект курса бэкенд-разработки Яндекс Практикума.

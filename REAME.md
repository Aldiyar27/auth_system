# Система Аутентификации и Авторизации

## Описание проекта

Это backend-приложение реализует собственную систему аутентификации и авторизации пользователей. Приложение построено на Django + DRF + Postgres.

Основные возможности:

* Регистрация, вход, выход, обновление профиля, мягкое удаление аккаунта.
* Авторизация на основе ролей и прав доступа.
* JWT-токены для аутентификации.

---

## 1. Аутентификация

* Используется email + пароль.
* Пароль хранится в базе в виде хэша (bcrypt).
* После успешного входа пользователю выдается **JWT-токен**, который используется для идентификации при последующих запросах через заголовок:

```
Authorization: Bearer <token>
```

* Middleware проверяет токен и присваивает `request.user`.

---

## 2. Авторизация

**Авторизация** — процесс проверки прав пользователя на действия с ресурсами.

* Пользователи имеют роли (`Role`).
* Возвращаются ошибки:

  * **401 Unauthorized** — пользователь не идентифицирован
  * **403 Forbidden** — пользователь идентифицирован, но нет прав

---

## 3. Структура базы данных

### Таблица `User`

| Поле          | Тип       | Описание                                   |
| ------------- | --------- | ------------------------------------------ |
| id            | serial    | Уникальный идентификатор                   |
| email         | varchar   | Email пользователя (уникальный)            |
| first_name    | varchar   | Имя                                        |
| last_name     | varchar   | Фамилия                                    |
| password_hash | varchar   | Хэш пароля (bcrypt)                        |
| is_active     | boolean   | Статус аккаунта, `False` после soft-delete |
| role_id       | integer   | Связь с ролью (FK Role)                    |
| created_at    | timestamp | Дата создания                              |

---

### Таблица `Role`

| Поле | Тип     | Описание                                            |
| ---- | ------- | --------------------------------------------------- |
| id   | serial  | Уникальный идентификатор                            |
| name | varchar | Название роли (`admin`, `manager`, `user`, `guest`) |

---

### Таблица `AccessRule`

| Поле                  | Тип     | Описание                                    |
| --------------------- | ------- | ------------------------------------------- |
| id                    | serial  | Уникальный идентификатор                    |
| role_id               | integer | FK на `Role`                                |
| element_id            | integer | FK на `BusinessElement`                     |
| read_permission       | boolean | Разрешение на просмотр собственных объектов |
| read_all_permission   | boolean | Разрешение на просмотр всех объектов        |
| create_permission     | boolean | Создание собственных объектов               |
| update_permission     | boolean | Обновление собственных объектов             |
| update_all_permission | boolean | Обновление всех объектов                    |
| delete_permission     | boolean | Удаление собственных объектов               |
| delete_all_permission | boolean | Удаление всех объектов                      |

---

## 4. Примеры данных

### Роли

| id | name    |
| -- | ------- |
| 1  | admin   |
| 2  | manager |
| 3  | user    |
| 4  | guest   |


### Правила доступа (пример)

| role_id | element_id | read_permission | read_all_permission | create_permission | update_permission | delete_permission |
| ------- | ---------- | --------------- | ------------------- | ----------------- | ----------------- | ----------------- |
| 1       | 1          | True            | True                | True              | True              | True              |
| 2       | 1          | True            | False               | True              | True              | False             |
| 3       | 1          | True            | False               | False             | False             | False             |

---

## 5. API

### 5.1 Пользователь

* `POST /api/register/` — регистрация
* `POST /api/login/` — вход, возвращает JWT
* `POST /api/delete_user/` — удаление пользователя

## 6. Установка

```bash
git clone <repo_url>
cd core
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

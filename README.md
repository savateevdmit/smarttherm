# SmartTherm LLM -  веб-интерфейс базы знаний

Демо-версия веб-приложения для управления базой знаний системы технической поддержки контроллеров SmartTherm. В целях безопасности приложение опубликовано без конфигурационного файла для доступа к основной БД и по умолчанию использует локальную SQLite .

## Запуск

```
git clone https://github.com/savateevdmit/smarttherm.git
cd smarttherm
docker compose up -d
```
После запуска приложение будет доступно по адресу:
```
http://127.0.0.1:8000/
```
Вход в веб-интерфейс:

- Логин: `admin`
- Пароль: `admin12345`

## Режим с MySQL и .env

Это демо-режим, приложение опубликовано без .env и использует локальную SQLite в целях безопасности. Создайте .env, чтобы подключиться к MySQL по шаблону:
```
# --- MySQL ---
DB_HOST=
DB_PORT=
DB_USER=
DB_PASSWORD=
DB_NAME=

# --- App ---
APP_SECRET_KEY=
SESSION_COOKIE_NAME=

COOKIE_SECURE=1

# Media
MEDIA_DIR=media
MAX_UPLOAD_MB=15

HF_TOKEN=

# Embeddings
EMBED_MODEL_ID=google/embeddinggemma-300m
EMBED_DEVICE=cuda
```

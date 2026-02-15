# 🚋 Tula Tram Delay Bot

Бот уведомляет о задержках трамваев в Туле на основе новых постов Telegram-каналов.

---

## 1️⃣ Создание бота через BotFather

1. Откройте @BotFather
2. Введите /newbot
3. Задайте имя и username
4. Скопируйте BOT_TOKEN

---

## 2️⃣ Получение API ID и API Hash

1. Перейдите на https://my.telegram.org
2. Войдите по номеру телефона
3. Откройте "API development tools"
4. Создайте приложение
5. Скопируйте:
   - API ID
   - API Hash

---

## 3️⃣ Настройка переменных окружения

На Railway / Replit добавить:

BOT_TOKEN=...
API_ID=...
API_HASH=...

---

## 4️⃣ Запуск локально

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python bot.py

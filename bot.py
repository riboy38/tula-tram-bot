import asyncio
import logging

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from telethon import TelegramClient

from config import BOT_TOKEN, API_ID, API_HASH, CHANNELS, CHECK_INTERVAL, ROUTE_COOLDOWN_MINUTES
from database import (
    init_db,
    add_subscriber,
    remove_subscriber,
    get_subscribers,
    is_subscribed,
    is_processed,
    mark_processed,
    can_notify_route,
    mark_route_notified,
)
from parser import is_relevant, extract_route, extract_location, extract_reason

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
telethon_client = TelegramClient("session", API_ID, API_HASH)


# === Commands ===

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("🚋 Бот уведомлений о задержках трамваев в Туле.\n\n/subcribe — подписаться")


@dp.message(Command("subscribe"))
async def subscribe(message: types.Message):
    add_subscriber(message.from_user.id)
    await message.answer("✅ Вы подписаны на уведомления.")


@dp.message(Command("unsubscribe"))
async def unsubscribe(message: types.Message):
    remove_subscriber(message.from_user.id)
    await message.answer("❌ Вы отписались.")


@dp.message(Command("status"))
async def status(message: types.Message):
    if is_subscribed(message.from_user.id):
        await message.answer("🔔 Вы подписаны.")
    else:
        await message.answer("🔕 Вы не подписаны.")


# === Monitor Channels ===

async def monitor_channels():
    await telethon_client.start()

    while True:
        try:
            for channel in CHANNELS:
                async for msg in telethon_client.iter_messages(channel, limit=10):
                    if not msg.text:
                        continue

                    if is_processed(channel, msg.id):
                        continue

                    mark_processed(channel, msg.id)

                    if not is_relevant(msg.text):
                        continue

                    route = extract_route(msg.text)
                    location = extract_location(msg.text)
                    reason = extract_reason(msg.text)

                    if route != "Уточняется":
                        if not can_notify_route(route, ROUTE_COOLDOWN_MINUTES):
                            continue
                        mark_route_notified(route)

                    link = f"https://t.me/{channel}/{msg.id}"

                    notification = (
                        "🚋 Задержка трамваев в Туле\n\n"
                        f"Маршрут: №{route}\n"
                        f"Район/улица: {location}\n"
                        f"Причина: {reason}\n\n"
                        f"🔗 Источник: {link}"
                    )

                    for user_id in get_subscribers():
                        try:
                            await bot.send_message(user_id, notification)
                        except Exception as e:
                            logging.error(f"Ошибка отправки {user_id}: {e}")

            await asyncio.sleep(CHECK_INTERVAL)

        except Exception as e:
            logging.error(f"Ошибка мониторинга: {e}")
            await asyncio.sleep(10)


async def main():
    init_db()
    asyncio.create_task(monitor_channels())
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

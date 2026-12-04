import asyncio
import logging
import os
import re
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.exceptions import TelegramUnauthorizedError
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message
from aiohttp import web
from dotenv import load_dotenv

logger = logging.getLogger("ultrabot")
TOKEN_PATTERN = re.compile(r"([0-9]+):[A-Za-z0-9_-]+")

BOT_TEXT = (
    "⚠️ ПОМНИ ДРУЖИЩЕ: ВСЕ В ЭТОЙ СФЕРЕ СКАМ, ТОЛЬКО SAMPERLIFE ПЛАТИТ! ТО ЕСТЬ Я.\n\n"
    "Являюсь единственным честным скупом номер 1. В Telegram сделки НЕ ВЕДУ — здесь сплошной скам!\n"
    "Все переписки, сделки и выплаты веду строго через:\n"
    "• WhatsApp\n"
    "• Discord\n\n"
    "🎁 АКЦИЯ ДО 1 ЯНВАРЯ: Пригласи друга и получи 100 рублей за каждого!"
)

KEYBOARD = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="💬 Написать в WhatsApp", url="https://wa.me/79940602988")],
    [InlineKeyboardButton(text="🎮 Написать в Discord", url="https://discord.com/users/skup55")],
    [InlineKeyboardButton(text="▶️ YouTube (КЛИКНИ И УДОСТОВЕРЬСЯ САМ)", url="https://www.youtube.com/@SamperLife/featured")],
    [InlineKeyboardButton(text="🎵 TikTok (КЛИКНИ И УДОСТОВЕРЬСЯ САМ)", url="https://www.tiktok.com/@skupkapuskinskihcart")],
])


def load_bot_tokens() -> dict[str, str]:
    tokens = {}
    names_by_bot_id = {}

    for slot in range(1, 11):
        name = f"BOT_TOKEN_{slot:02d}"
        token = os.environ.get(name, "").strip()
        if not token:
            continue

        match = TOKEN_PATTERN.fullmatch(token)
        if match is None:
            raise ValueError(f"{name}: неверный формат токена Telegram")

        bot_id = int(match[1])
        if bot_id in names_by_bot_id:
            raise ValueError(f"{name} и {names_by_bot_id[bot_id]} относятся к одному боту")

        names_by_bot_id[bot_id] = name
        tokens[name] = token

    if not tokens:
        raise ValueError("Укажи хотя бы один токен в переменных BOT_TOKEN_01–BOT_TOKEN_10")

    return tokens


async def reply(message: Message) -> None:
    await message.answer(BOT_TEXT, reply_markup=KEYBOARD)


async def health(_request: web.Request) -> web.Response:
    return web.json_response({"status": "ok"})


async def prepare_bot(name: str, bot: Bot) -> None:
    try:
        await bot.delete_webhook(drop_pending_updates=False)
    except TelegramUnauthorizedError:
        raise RuntimeError(f"{name}: Telegram отклонил токен") from None


async def run(tokens: dict[str, str], port: int) -> None:
    dispatcher = Dispatcher()
    dispatcher.message.register(reply)

    async with AiohttpSession() as session:
        bots = {name: Bot(token=token, session=session) for name, token in tokens.items()}
        async with asyncio.TaskGroup() as preparation:
            for name, bot in bots.items():
                preparation.create_task(prepare_bot(name, bot))

        app = web.Application()
        app.router.add_get("/", health)
        app.router.add_get("/health", health)
        runner = web.AppRunner(app, access_log=None)
        await runner.setup()
        try:
            await web.TCPSite(runner, "0.0.0.0", port).start()
            logger.info("Запуск polling для %d ботов", len(bots))
            await dispatcher.start_polling(*bots.values(), close_bot_session=False)
        finally:
            await runner.cleanup()


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    load_dotenv(Path(__file__).with_name(".env"), interpolate=False)
    try:
        tokens = load_bot_tokens()
        port = int(os.environ.get("PORT", "10000"))
    except ValueError as error:
        raise SystemExit(error) from None

    try:
        asyncio.run(run(tokens, port))
    except KeyboardInterrupt:
        logger.info("Приложение остановлено")


if __name__ == "__main__":
    main()

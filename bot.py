
import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🐶 درباره Woofy",
                callback_data="about"
            )
        ],
        [
            InlineKeyboardButton(
                text="💜 راهنما",
                callback_data="help"
            )
        ]
    ])

    await message.answer(
        "سلام! من Woofy هستم 🐶💜\n"
        "به دنیای بنفش و آبی من خوش اومدی!",
        reply_markup=keyboard
    )


@dp.callback_query()
async def buttons(callback):
    if callback.data == "about":
        await callback.message.answer(
            "من Woofy هستم؛ دوست پشمالوی تو! 🐾"
        )
    elif callback.data == "help":
        await callback.message.answer(
            "برای شروع دستور /start رو بفرست."
        )

    await callback.answer()


async def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

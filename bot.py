import os
from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import CommandStart
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

import asyncio

from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv('TG_BOT_TOKEN')
TG_GROUP_LINK = os.getenv('TG_GROUP_LINK')

bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: types.Message, state: FSMContext):
    await message.answer('привет-привет, для участников боталки требования простые и логичные: \n - Взаимопомощь \n - .....')
    kbrd = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Да, я всё прочитал и согласен",
                    callback_data="agree",
                )
            ],
            [
                InlineKeyboardButton(
                    text="Нет, они меня не устраивают",
                    callback_data="disagree",
                ),
            ]])
    await message.answer('Ты согласен с этими правилами?', reply_markup=kbrd)


@dp.callback_query()
async def process_cont(callback: types.CallbackQuery):
    await callback.answer()
    if callback.data == "agree":
        await callback.message.edit_text(f"Welcome to the club, buddy\n\n{TG_GROUP_LINK}")
    else:
        await callback.message.edit_text("Жаль это слышать..\nПередумаешь - перезапусти бота (/start)")


async def main():
    print("Бот запускается...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

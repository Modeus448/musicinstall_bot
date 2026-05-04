from aiogram import F, Router
import yt_dlp
import os
import asyncio
from aiogram.types import CallbackQuery, Message, FSInputFile
from aiogram.filters import CommandStart, Command 

routter = Router()
def download_audio(url):
    file_name = "%(artist)s - %(title)s.%(ext)s"
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': file_name,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',},
            {
                'key': 'FFmpegMetadata',}

        ],
        'quiet': True,
        }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info).rsplit('.', 1)[0] + '.mp3'

    return {
            "file": filename,
            "title": info.get('title', 'Unknown Title'),
            "artist": info.get('artist', 'Unknown Artist')
            }

@routter.message(CommandStart())
async def start_command(message: Message):
    await message.answer("Привет! Я бот для скачивания мзики. Отправлаєш мені силку на YouTube або SoundCloud і я скачаю тобі їх")

@routter.message(Command('help'))
async def help_command(message: Message):
    await message.answer("Просто відправ мені силку на YouTube або SoundCloud, і я скачаю його для тебе у форматі MP3.")

@routter.message()
async def handle_message(message: Message):
    url = message.text.strip()    

    if not ("youtube.com" in url or "youtu.be" in url or "soundcloud.com" in url):
        await message.answer("Будь ласка, відправте силку на YouTube або SoundCloud.")
        return

    msg = await message.answer("Скачування...")

    try:
        audio_file = await asyncio.to_thread(download_audio, url)

        if not os.path.exists(audio_file["file"]):
            await msg.edit_text("Файл не знайдено 😢")
            return

        audio = FSInputFile(audio_file["file"])

        await message.answer_audio(
            audio=audio,
            title=audio_file["title"],
            performer=audio_file["artist"],
        )

        os.remove(audio_file["file"])
        await msg.delete()

    except Exception as e:
        #await msg.edit_text(f"Ошибка:\n{e}")
        print(e)

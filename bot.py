#!/usr/bin/python3
import os
import telebot
import time
import logging
import sys
import traceback
from dotenv import load_dotenv
from telebot import types

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)


load_dotenv()

token = os.getenv('TELEGRAM_BOT_TOKEN')
if not token:
    logger.error("Не найден переменная окружения TELEGRAM_BOT_TOKEN. Укажите её в файле .env")
    sys.exit(1)

bot = telebot.TeleBot(token)

@bot.message_handler(commands=['start'])                                            #команда /start. Приветственное сообщение, оглавление
def start_message(message):                                                         #сообщение при отправке команды
    markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1=types.KeyboardButton("beginner's set (B1-B2)")
    item2=types.KeyboardButton("CAE, CPE tests (C1-C2)")
    item3=types.KeyboardButton("linguistic puzzles practice")
    item4=types.KeyboardButton("textbooks (B2-C2)")
    item5=types.KeyboardButton("grammar practice")
    item6=types.KeyboardButton("phrasal verbs")
    item7=types.KeyboardButton("idioms")
    item8=types.KeyboardButton("country studies")
    markup.add(item1)
    markup.add(item2)
    markup.add(item3)
    markup.add(item4)
    markup.add(item5)
    markup.add(item6)
    markup.add(item7)
    markup.add(item8)
    bot.send_message(message.chat.id,'Здравствуйте, вас приветствует бот канала Bitesize English',reply_markup=markup)

@bot.message_handler(content_types=['text'])        #группа beginner's set (B1-B2)
def button_message(message):
    if message.text == "beginner's set (B1-B2)" or message.text == "Back to BS":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        beginners_set_item1=types.KeyboardButton("Use of English by Moutsou")
        beginners_set_item2=types.KeyboardButton("Idioms")
        beginners_set_item3=types.KeyboardButton("Phrasal Verbs")
        beginners_set_item4=types.KeyboardButton("Upstream intermediate")
        beginners_set_item5=types.KeyboardButton("Grammar and Vocabulary")
        beginners_set_item6=types.KeyboardButton("Back to start")
        markup.add(beginners_set_item1)
        markup.add(beginners_set_item2)
        markup.add(beginners_set_item3)
        markup.add(beginners_set_item4)
        markup.add(beginners_set_item5)
        markup.add(beginners_set_item6)
        bot.send_message(message.chat.id,"Beginners set (B1-B2) https://t.me/b1tesize_english/141",reply_markup=markup)
    if message.text == "Use of English by Moutsou":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to BS")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Use of English by Moutsou", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/d/WvDAtyzGBL6KNQ", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/abb8u0hDIzsWig", reply_markup=markup)
    if message.text == "Idioms":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to BS")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "A Good Turn of Phrase - Idioms", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/KEbwDZYLjUQifQ", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/hzRscp_1ehQy5Q", reply_markup=markup)
    if message.text == "Phrasal Verbs":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to BS")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "A Good Turn of Phrase - Phrasal Verbs", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/4c8oOAxVS6wCbA", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/5tqieZ_LGbH6Yw", reply_markup=markup)
    if message.text == "Upstream intermediate":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to BS")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Upstream Intermediate Textbook", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/FcKGOtLx9iPRFw", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/3d2BV5tUNj3ROg", reply_markup=markup)
    if message.text == "Grammar and Vocabulary":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to BS")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Grammar and Vocabulary for First Certificate by Prodromou", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/QLdMNBlpj1VHsg", reply_markup=markup)


    if message.text == "CAE, CPE tests (C1-C2)" or message.text == "Back to CAE/CPE":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        beginners_set_item1=types.KeyboardButton("Advanced Trainer Cambridge Eng")
        beginners_set_item2=types.KeyboardButton("Advanced Testbuilder")
        beginners_set_item3=types.KeyboardButton("Cambridge Certificate of Profi")
        beginners_set_item4=types.KeyboardButton("Back to start")
        markup.add(beginners_set_item1)
        markup.add(beginners_set_item2)
        markup.add(beginners_set_item3)
        markup.add(beginners_set_item4)
        bot.send_message(message.chat.id,"books with CAE and CPE practice tests (C1-C2)",reply_markup=markup)
    if message.text == "Advanced Trainer Cambridge Eng":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to CAE/CPE")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Advanced Trainer Cambridge English by Felicity O’Dell - C1", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/HHR5U8r_FrTKWQ", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/d/lsRe7RJ2_0lKIA", reply_markup=markup)
    if message.text == "Advanced Testbuilder":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to CAE/CPE")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Advanced Testbuilder by Amanda French - C1", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/d/dha1KJezA5bHQQ", reply_markup=markup)
    if message.text == "Cambridge Certificate of Profi":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to CAE/CPE")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Cambridge Certificate of Proficiency in English 1 - C2", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/LDgLZTP1Sp_47g", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/QfUK-QrrYcLRIg", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/d/ZitBSpBPTE5Vtw", reply_markup=markup)


    if message.text == "linguistic puzzles practice" or message.text == "Back to LPP":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        beginners_set_item1=types.KeyboardButton("Test Your Vocabulary 5")
        beginners_set_item2=types.KeyboardButton("Advanced Vocabulary and Idioms")
        beginners_set_item3=types.KeyboardButton("1000 Trios")
        beginners_set_item4=types.KeyboardButton("Great Lengths")
        beginners_set_item5=types.KeyboardButton("Back to start")
        markup.add(beginners_set_item1)
        markup.add(beginners_set_item2)
        markup.add(beginners_set_item3)
        markup.add(beginners_set_item4)
        markup.add(beginners_set_item5)
        bot.send_message(message.chat.id,"linguistic puzzles practice https://t.me/b1tesize_english/324",reply_markup=markup)
    if message.text == "Test Your Vocabulary 5":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to LPP")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Test Your Vocabulary 5 by Peter Watcyn-Jones and Mark Farrell", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/Nh9W9-aOEgdBDg", reply_markup=markup)
    if message.text == "Advanced Vocabulary and Idioms":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to LPP")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Advanced Vocabulary and Idioms by B J Thomas", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/WSJezqCDLhMN5A", reply_markup=markup)
    if message.text == "1000 Trios":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to LPP")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Cambridge Certificate of Proficiency in English 1 - C2", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/LDgLZTP1Sp_47g", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/QfUK-QrrYcLRIg", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/d/ZitBSpBPTE5Vtw", reply_markup=markup)
    if message.text == "Great Lengths":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to LPP")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Great Lengths by Artem Gulov", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/mEzBtTKCEshNBw", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/EL0JtoPe5LNhuw", reply_markup=markup)


    if message.text == "textbooks (B2-C2)" or message.text == "Back to TB":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        beginners_set_item1=types.KeyboardButton("Upstream Advanced Textbook C1")
        beginners_set_item2=types.KeyboardButton("On Screen C2")
        beginners_set_item3=types.KeyboardButton("Upstream Intermediate B2")
        beginners_set_item4=types.KeyboardButton("CPE Use of English C2")
        beginners_set_item5=types.KeyboardButton("Back to start")
        markup.add(beginners_set_item1)
        markup.add(beginners_set_item2)
        markup.add(beginners_set_item3)
        markup.add(beginners_set_item4)
        markup.add(beginners_set_item5)
        bot.send_message(message.chat.id,"textbooks (B2-C2)",reply_markup=markup)
    if message.text == "Upstream Advanced Textbook C1":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to TB")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Upstream Advanced Textbook - C1", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/kUiIkhi78jq89w", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/meKlJ6ADcZL44A", reply_markup=markup)
    if message.text == "On Screen C2":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to TB")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "On Screen - C2", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/XCraB4jq2TbV-w", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/7qIdTL6dyVNJAg", reply_markup=markup)
    if message.text == "Upstream Intermediate B2":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to TB")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Upstream Intermediate Textbook - B2", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/3d2BV5tUNj3ROg", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/FcKGOtLx9iPRFw", reply_markup=markup)
    if message.text == "CPE Use of English C2":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to TB")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "CPE Use of English by Virginia Evans - C2", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/1QooDBfjyXLnyA", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/zmOmg1BEcKONKA", reply_markup=markup)


    if message.text == "grammar practice" or message.text == "Back to GrPr":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        beginners_set_item1=types.KeyboardButton("Advanced Language Practice")
        beginners_set_item2=types.KeyboardButton("New Proficiency Gold Exam Maximiser")
        beginners_set_item3=types.KeyboardButton("Cambridge Proficiency 100 Key Word")
        beginners_set_item4=types.KeyboardButton("CPE Use of English")
        beginners_set_item5=types.KeyboardButton("Back to start")
        markup.add(beginners_set_item1)
        markup.add(beginners_set_item2)
        markup.add(beginners_set_item3)
        markup.add(beginners_set_item4)
        markup.add(beginners_set_item5)
        bot.send_message(message.chat.id,"grammar practice https://t.me/b1tesize_english/307",reply_markup=markup)
    if message.text == "Advanced Language Practice":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to GrPr")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Advanced Language Practice by Michael Vince", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/rqsvyQQiM9Tv-g", reply_markup=markup)
    if message.text == "New Proficiency Gold Exam Maximiser":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to GrPr")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "New Proficiency Gold Exam Maximiser by Richard Mann", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/0eWHttM0b9MjBw", reply_markup=markup)
    if message.text == "Cambridge Proficiency 100 Key Word":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to GrPr")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Cambridge Proficiency 100 Key Word Transformations", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/ed34au05zna8Qg", reply_markup=markup)
    if message.text == "CPE Use of English":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to GrPr")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "CPE Use of English by Virginia Evans", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/1QooDBfjyXLnyA", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/zmOmg1BEcKONKA", reply_markup=markup)


    if message.text == "phrasal verbs" or message.text == "Back to PV":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        beginners_set_item1=types.KeyboardButton("A Good Turn of Phrase")
        beginners_set_item2=types.KeyboardButton("The Ultimate Phrasal Verb Book")
        beginners_set_item3=types.KeyboardButton("English Phrasal Verbs in Use")
        beginners_set_item4=types.KeyboardButton("Back to start")
        markup.add(beginners_set_item1)
        markup.add(beginners_set_item2)
        markup.add(beginners_set_item3)
        markup.add(beginners_set_item4)
        bot.send_message(message.chat.id,"phrasal verbs https://t.me/b1tesize_english/109",reply_markup=markup)
    if message.text == "A Good Turn of Phrase":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to PV")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "A Good Turn of Phrase - Phrasal Verbs", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/4c8oOAxVS6wCbA", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/5tqieZ_LGbH6Yw", reply_markup=markup)
    if message.text == "The Ultimate Phrasal Verb Book":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to PV")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "The Ultimate Phrasal Verb Book by Carl Hart", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/YLUfxKL5eNUIVA", reply_markup=markup)
    if message.text == "English Phrasal Verbs in Use":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to PV")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "English Phrasal Verbs in Use by Michael McCarthy and Felicity O’Dell", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/p32xC4ckI0RKUg", reply_markup=markup)


    if message.text == "idioms" or message.text == "Back to I":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        beginners_set_item1=types.KeyboardButton("A Good Turn of Phrase - Idioms")
        beginners_set_item2=types.KeyboardButton("English Idioms, Exercises on Idioms")
        beginners_set_item3=types.KeyboardButton("English Idioms in Use")
        beginners_set_item4=types.KeyboardButton("Back to start")
        markup.add(beginners_set_item1)
        markup.add(beginners_set_item2)
        markup.add(beginners_set_item3)
        markup.add(beginners_set_item4)
        bot.send_message(message.chat.id,"Idioms https://t.me/b1tesize_english/109",reply_markup=markup)
    if message.text == "A Good Turn of Phrase - Idioms":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to I")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "A Good Turn of Phrase - Idioms", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/KEbwDZYLjUQifQ", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/hzRscp_1ehQy5Q", reply_markup=markup)
    if message.text == "English Idioms, Exercises on Idioms":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to I")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "English Idioms, Exercises on Idioms by Jennifer Seidl", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/YfAjWe6oDfHGAQ", reply_markup=markup)
    if message.text == "English Idioms in Use":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to I")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "English Idioms in Use by Michael McCarthy and Felicity O’Dell", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/d/c_UeurwUNiEVEA", reply_markup=markup)


    if message.text == "country studies" or message.text == "Back to CS":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        beginners_set_item1=types.KeyboardButton("Britain the Country and People")
        beginners_set_item2=types.KeyboardButton("Back to start")
        markup.add(beginners_set_item1)
        markup.add(beginners_set_item2)
        bot.send_message(message.chat.id,"country studies https://t.me/b1tesize_english/92",reply_markup=markup)
    if message.text == "Britain the Country and People":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        UOE_item1=types.KeyboardButton("Back to CS")
        markup.add(UOE_item1)
        bot.send_message(message.chat.id, "Britain: the Country and Its People by James O’Driscol", reply_markup=markup)
        bot.send_message(message.chat.id, "https://disk.yandex.ru/i/UJMQx4a_Rnz5gQ", reply_markup=markup)


    if message.text == "Back to start":
        markup=types.ReplyKeyboardMarkup(resize_keyboard=True)
        item1=types.KeyboardButton("beginner's set (B1-B2)")
        item2=types.KeyboardButton("CAE, CPE tests (C1-C2)")
        item3=types.KeyboardButton("linguistic puzzles practice")
        item4=types.KeyboardButton("textbooks (B2-C2)")
        item5=types.KeyboardButton("grammar practice")
        item6=types.KeyboardButton("phrasal verbs")
        item7=types.KeyboardButton("idioms")
        item8=types.KeyboardButton("country studies")
        markup.add(item1)
        markup.add(item2)
        markup.add(item3)
        markup.add(item4)
        markup.add(item5)
        markup.add(item6)
        markup.add(item7)
        markup.add(item8)
        bot.send_message(message.chat.id,'Здравствуйте, вас приветствует бот канала Bitesize English',reply_markup=markup)

def run_bot():
    restart_count = 0
    while restart_count < 10:  
        try:
            logger.info(f"Запуск бота, попытка #{restart_count + 1}")
            bot.polling(none_stop=True, interval=0, timeout=60)
        except Exception as e:
            restart_count += 1
            logger.error(f"Ошибка polling: {e}")
            logger.error(traceback.format_exc())
            if restart_count >= 10:
                logger.error("Достигнут лимит перезапусков")
                break
            wait_time = min(30 * restart_count, 300)  # Экспоненциальная задержка
            logger.info(f"Перезапуск через {wait_time} секунд")
            time.sleep(wait_time)

if __name__ == "__main__":
    logger.info("Бот запускается...")
    run_bot()
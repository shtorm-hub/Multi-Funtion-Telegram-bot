from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
import random
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()

TOKEN = os.getenv("TOKEN")

greetings = {
    "сәлем", 
    "привет"
}
answers = {
    "ассалаумағалейкум": "Уағалейкумассалам",
    "автор": "Менің авторым: Еламан",
    "сені кім істеді": "Менің авторым: Elaman",
    "қалың қалай?": "Жақсы сұрағаның үшін рахмет, өзің қалайсың?",
    "қалайсың": "Жақсы сұрағаның үшін рахмет, өзің қалайсың?",
    "как ты?": "Хорошо, спасибо что спросил, сам как?",
    "жақсы": "Күнің әрі қарай жақсы өте берсін <З",
    "хорошо": "Класс будь всегда на позитиве <З",
    "норм": "Күнің әдемі өтсін",
    "хахаха": "уахахах, Не үшін күліп жатырмыз? "
    }

def cur_time():
    return datetime.now().strftime("%d/%m/%Y %H:%M:%S")

async def start(update: Update, 
                context: ContextTypes.DEFAULT_TYPE):
    name = update.effective_user.first_name

    await update.message.reply_text(f"Сәлем {name}! Мен Telegram ботпын.")

async def help_command(update: Update, 
                       context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Қолжетімді командалар \n" \
        "/start - Бастау \n" \
        "/help - көмек, командалар көру \n" \
        "/about - бот туралы ақпарат \n" \
        "/random - кездейсоқ сан шығару (Диапозон өзің таңдайсың) \n" \
        "/dice - кубик лақтыру \n" \
        "/coin - тиынды лақтыру \n" \
        "/userinfo - сен туралы ақпарат \n" \
        "/time - уақыт және күн \n" \
        "/repeat - жазған сөзіңді қайталау \n" \
        "/reitings - Оқу кезіндегі Рейтинг_1 немесе Рейтинг_2 ні санау, \n" \
                "Қолданылуы: /reitings Сред.успеваемость Рубежныйдың бағасы, пробел арқылы!\n" \
        "/exam - Қортынды бағаны білі үшін\n" \
                "Қолданылуы: Рейтинг допуска Сессия бағасы, Пробел арқылы!")

async def about(update: Update, 
                context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Версия бота: 0.8 \n" \
                                    "Автор бота: Elaman")

async def random_number(update: Update , 
                        context: ContextTypes.DEFAULT_TYPE):
    
    if len(context.args) != 2:
        await update.message.reply_text("Қолданылуы: '/random 1 100'")
        return
        
    try:
        start = int(context.args[0])
        end = int(context.args[1])
    except ValueError:
        await update.message.reply_text("Тек сандар енгізуге болады! \n" \
                                            "Қолданылуы: /random 1 50")
        return
        
    if start > end:
        await update.message.reply_text("Бірінші сан кіші болу керек")
        return
        
    await update.message.reply_text(f"Кездейсоқ сан: {random.randint(start, end)}")
    

async def dice(update: Update, 
               context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Кубик = {random.randint(1, 6)}")

async def repeat_message(update: Update, 
                         context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text.lower()
    name = update.effective_user.first_name
    if text in greetings:
        await update.message.reply_text(f"Сәлем {name}")
    elif text in answers:
        await update.message.reply_text(answers[text])
    elif text in ["время", "уақыт", "дата"]:
        await update.message.reply_text(f"Бүгінгі күн және уақыт: {cur_time()}")
    else:
        await update.message.reply_text("Өкінішке орай бұл" 
                                        f" сөзге '{update.message.text}' жауабым жоқ")

async def coin(update: Update, 
               context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Тиын = {random.choice(['Орел', 'Решка'])}")

async def user_info(update: Update, 
                    context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"ID = {update.effective_user.id} \n"
                                    f"Атың = {update.effective_user.first_name}")
    
async def command_time(update: Update, 
               context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Бүгінгі күн және уақыт: {cur_time()}")

async def repeat(update: Update,
                 context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Қолданылуы: /repeat мәтін")
        return
    
    await update.message.reply_text(" ".join(context.args))


async def reiting1_or_reiting2(update: Update,
                                context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 2:
        await update.message.reply_text("Қолданылуы: '/reitings 75 65'")
        return

    try:
        num1 = int(context.args[0])
        num2 = int(context.args[1])
    except ValueError:
        await update.message.reply_text("Тек сандар енгізу керек!!!\n" \
                                        "Қолданылуы: '/reitings 100 50'")
        return

    reiting = (num1 + num2) / 2 
    await update.message.reply_text(f"Сенің Рейтингің: {reiting} тең")


async def exam(update: Update,
               context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 2:
        await update.message.reply_text("Қолданылуы: '/exam 50 95'")
        return

    try:
        num1 = int(context.args[0])
        num2 = int(context.args[1])
    except ValueError:
        await update.message.reply_text("Тек сандар енгізу керек!!!!\n" \
                                        "Қолданылуы: '/exam 90 90'")
        return

    result_exam = (num1 * 0.6) + (num2 * 0.4)
    await update.message.reply_text(f"Қорытынды баға: {result_exam} тең!")


async def unknown(update: Update,
                  context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Белгісіз команда \n" \
    "Бүкіл қолжетімді командалар '/help'-та көрсетілген ")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("about", about))
app.add_handler(CommandHandler("random", random_number))
app.add_handler(CommandHandler("dice", dice))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, repeat_message))
app.add_handler(CommandHandler("coin", coin))
app.add_handler(CommandHandler("userinfo", user_info))
app.add_handler(CommandHandler("time", command_time))
app.add_handler(CommandHandler("repeat", repeat))
app.add_handler(CommandHandler("reitings", reiting1_or_reiting2))
app.add_handler(CommandHandler("exam", exam))
app.add_handler(MessageHandler(filters.COMMAND, unknown))

app.run_polling()
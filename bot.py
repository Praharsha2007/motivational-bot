import random
import requests
from datetime import time
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes
)

# ----------- Quotes & Categories -----------
local_quotes = [
    "Believe in yourself and all that you are.",
    "Every day is a new chance to grow.",
    "Push harder than yesterday if you want a different tomorrow.",
    "Small steps every day lead to big results.",
    "Your only limit is your mind.",
    "Be stronger than your excuses.",
    "You are capable of amazing things.",
    "Progress, not perfection.",
    "You didn’t come this far to only come this far.",
    "Great things never come from comfort zones."
]

categories = {
    "study": [
        "Study now, shine later.",
        "Push yourself — no one else will do it for you.",
        "The expert in anything was once a beginner.",
        "Wake up with determination, go to bed with satisfaction.",
        "Success doesn’t come to you — you go to it.",
        "Focus on progress, not perfection.",
        "Learning is never done without errors and defeat.",
        "Dream big, study hard, stay humble.",
        "Don’t wish for it. Work for it.",
        "Discipline is the bridge between goals and success."
    ],
    "success": [
        "Success is built daily.",
        "Dream big. Work hard. Stay focused.",
        "Your future is created by what you do today.",
        "Don’t watch the clock; do what it does — keep going.",
        "Action is the foundational key to all success.",
        "If you want to fly, give up everything that weighs you down.",
        "Success doesn’t just find you — you have to go out and get it.",
        "The harder you work for something, the greater you’ll feel when you achieve it.",
        "Doubt kills more dreams than failure ever will.",
        "Stay patient and trust your journey."
    ],
    "gym": [
        "Don’t stop when you’re tired. Stop when you’re done.",
        "Train hard, stay humble.",
        "Sweat is just fat crying.",
        "Your body can stand almost anything — it’s your mind you have to convince.",
        "No pain, no gain.",
        "When you feel like quitting, remember why you started.",
        "The only bad workout is the one you didn’t do.",
        "Strong mind. Strong body.",
        "Push yourself because no one else is going to do it for you.",
        "You don’t have to be extreme, just consistent."
    ],
    "confidence": [
        "Believe you can and you're halfway there.",
        "Confidence is the best outfit. Rock it and own it!",
        "You are stronger than you think.",
        "Don’t let anyone dull your sparkle.",
        "Trust yourself — you’ve survived a lot, and you’ll survive whatever’s next.",
        "You are enough just as you are.",
        "Stop doubting yourself, work hard, and make it happen.",
        "Be proud of how far you’ve come.",
        "You have within you right now everything you need to deal with whatever the world throws at you.",
        "Believe in your infinite potential."
    ]
}

compassion_quotes = [
    "It’s okay to not be okay. You’re doing your best.",
    "You are loved, you are enough, and you matter.",
    "Take a deep breath — this moment will pass.",
    "Be kind to yourself today. You deserve peace.",
    "You’re stronger than you feel right now.",
    "Healing is not linear. One step at a time ❤️",
    "You are not alone — there’s always hope.",
    "Rest is productive too.",
    "Your feelings are valid. Always.",
    "Give yourself the same kindness you give others."
]

# ----------- Helper Functions -----------
def get_api_quote():
    """Fetch a quote from ZenQuotes API"""
    try:
        response = requests.get("https://zenquotes.io/api/random", timeout=5)
        data = response.json()
        return f"{data[0]['q']} — {data[0]['a']}"
    except Exception:
        return random.choice(local_quotes)

# ----------- Command Handlers -----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to the *Motivational & Compassion Bot!* 🌟\n\n"
        "Type /category to choose your motivation type, /compassion for kind words, "
        "or /help to see everything I can do."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✨ *Here’s what I can do for you:*\n\n"
        "/start - Welcome message\n"
        "/category - Choose a motivation type\n"
        "/compassion - Comforting & kind quotes\n"
        "/subscribe - Get daily motivation every morning ☀️\n"
        "/unsubscribe - Stop daily messages\n"
        "/mood - Tell me how you feel 💭\n"
        "/help - Show this help message"
    )

async def category(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🌟 Random Quote", callback_data="random")],
        [InlineKeyboardButton("📚 Study", callback_data="study"),
         InlineKeyboardButton("💪 Gym", callback_data="gym")],
        [InlineKeyboardButton("🏆 Success", callback_data="success"),
         InlineKeyboardButton("🔥 Confidence", callback_data="confidence")],
        [InlineKeyboardButton("💖 Compassion", callback_data="compassion")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Click a button to get your motivational or compassionate quote:",
        reply_markup=reply_markup
    )

# ----------- Inline Button Handler -----------
async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data in ["random", "study", "success", "gym", "confidence", "compassion"]:
        if data == "random":
            quote = get_api_quote()
        elif data == "compassion":
            quote = random.choice(compassion_quotes)
        else:
            quote = random.choice(categories.get(data, local_quotes))

        keyboard = [
            [InlineKeyboardButton("✨ Another Quote", callback_data=data)],
            [InlineKeyboardButton("❌ Exit", callback_data="exit")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(
            text=f"{quote}\n\nWould you like another one?",
            reply_markup=reply_markup
        )

    elif data == "exit":
        await query.edit_message_text(
            "Thanks for using the Motivational Bot! 🌟 Type /category anytime to get more quotes!"
        )

# ----------- Compassion Command -----------
async def compassion(update: Update, context: ContextTypes.DEFAULT_TYPE):
    quote = random.choice(compassion_quotes)
    keyboard = [
        [InlineKeyboardButton("💖 Another", callback_data="compassion")],
        [InlineKeyboardButton("❌ Exit", callback_data="exit")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        f"{quote}\n\nWould you like another comforting message?",
        reply_markup=reply_markup
    )

# ----------- Mood Command -----------
async def mood(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💭 How are you feeling today? (happy, sad, tired, stressed, anxious, motivated)"
    )

async def mood_response(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mood = update.message.text.lower()
    moods = {
        "happy": "That’s wonderful! Keep spreading your light 🌟",
        "sad": "I’m sorry you’re feeling that way. Remember — feelings come and go, but you remain strong ❤️",
        "tired": "Rest if you must, but don’t quit. Tomorrow is a new chance 🌅",
        "stressed": "Take a deep breath. You’ve overcome so much already. One thing at a time 💪",
        "anxious": "It’s okay to pause. You are safe right now. Inhale… exhale… 🕊️",
        "motivated": "That’s the spirit! Keep that fire burning 🔥"
    }
    reply = moods.get(mood, "I hear you ❤️ Whatever you’re feeling, it’s valid.")
    await update.message.reply_text(reply)

# ----------- Daily Motivation (Subscribe) -----------
async def send_daily_quote(context: ContextTypes.DEFAULT_TYPE):
    quote = get_api_quote()
    await context.bot.send_message(chat_id=context.job.chat_id, text=f"🌞 Good morning!\n\n{quote}")

async def subscribe(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    context.job_queue.run_daily(send_daily_quote, time(hour=8, minute=0), chat_id=chat_id)
    await update.message.reply_text("✅ You’re subscribed to daily motivation! You’ll get a message every morning ☀️")

async def unsubscribe(update: Update, context: ContextTypes.DEFAULT_TYPE):
    current_jobs = context.job_queue.jobs()
    for job in current_jobs:
        if job.chat_id == update.message.chat_id:
            job.schedule_removal()
    await update.message.reply_text("❌ You’ve unsubscribed from daily motivation.")

# ----------- Random Quote Message Handler -----------
async def quote_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    quote = get_api_quote()
    keyboard = [
        [InlineKeyboardButton("✨ Another Quote", callback_data="random")],
        [InlineKeyboardButton("❌ Exit", callback_data="exit")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(f"{quote}\n\nWould you like another one?", reply_markup=reply_markup)

# ----------- Main Function -----------
def main():
    TOKEN = "8089546800:AAF4lNnboVR5T2sRipRL3tz3J7tuy3tyDok"  # <-- Replace if needed

    app = ApplicationBuilder().token(TOKEN).build()

    # Command Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("category", category))
    app.add_handler(CommandHandler("compassion", compassion))
    app.add_handler(CommandHandler("mood", mood))
    app.add_handler(CommandHandler("subscribe", subscribe))
    app.add_handler(CommandHandler("unsubscribe", unsubscribe))

    # Message + Button Handlers
    app.add_handler(CallbackQueryHandler(button_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, mood_response))

    print("🤖 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()


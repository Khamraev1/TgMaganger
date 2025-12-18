from telegram import Update
from telegram.ext import ContextTypes

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /start command: Friendly intro.
    """
    user_first_name = update.effective_user.first_name
    text = (
        f"Welcome {user_first_name}! 👋\n\n"
        "I’m the Google Anti-Gravity Research Bot.\n"
        "Google says it’s *almost* ready… physics says not yet.\n\n"
        "Try these commands:\n"
        "/antigravity - What is it?\n"
        "/isitreel - The truth\n"
        "/physics - Learn something real\n"
        "/myth - Bust a myth\n"
        "/funmode - Toggle sarcasm\n\n"
        "📢 *Broadcasting Commands:*\n"
        "/setchannel @channel - Set target\n"
        "/setlanguage uz - Set language (uz, en, etc)\n"
        "/setfrequency 60 - Set interval (mins)\n"
        "/startbroadcast - Start posting\n"
        "/stopbroadcast - Stop posting"
    )
    await update.message.reply_text(text, parse_mode='Markdown')

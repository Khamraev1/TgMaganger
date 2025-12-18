import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

from bot.handlers import start, gravity, myths, funmode, channel
from bot.ai import responder, llm_responder
from bot.utils import intent_detection

# Load environment variables
load_dotenv()

# Logging setup
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Central message handler for AI interaction.
    """
    user_text = update.message.text
    user_id = update.effective_user.id
    
    # Check fun mode state
    is_fun_mode = context.user_data.get('fun_mode', False)
    
    # Check for specific channel intent first (hardcoded logic)
    intent = intent_detection.detect_intent(user_text)
    if intent == 'potential_channel':
        # Safely reply with the detected text
        await update.message.reply_text(
            f"That looks like a channel name! To set it as the broadcast target, please use the command:\n\n`/setchannel {user_text}`",
            parse_mode='Markdown'
        )
        return

    # Use LLM for everything else
    response = llm_responder.generate_llm_response(user_text, is_fun_mode)
    
    await update.message.reply_text(response)

if __name__ == '__main__':
    token = os.getenv('BOT_TOKEN')
    if not token:
        print("Error: BOT_TOKEN not found in .env file.")
        exit(1)

    application = ApplicationBuilder().token(token).build()

    # Register Command Handlers
    application.add_handler(CommandHandler('start', start.start_command))
    application.add_handler(CommandHandler('antigravity', gravity.antigravity_command))
    application.add_handler(CommandHandler('isitreel', gravity.isitreel_command))
    application.add_handler(CommandHandler('physics', gravity.physics_command))
    application.add_handler(CommandHandler('myth', myths.myth_command))
    application.add_handler(CommandHandler('funmode', funmode.funmode_command))

    # Channel Broadcasting Handlers
    application.add_handler(CommandHandler('setchannel', channel.set_channel_command))
    application.add_handler(CommandHandler('setfrequency', channel.set_frequency_command))
    application.add_handler(CommandHandler('setlanguage', channel.set_language_command))
    application.add_handler(CommandHandler('startbroadcast', channel.start_broadcast_command))
    application.add_handler(CommandHandler('stopbroadcast', channel.stop_broadcast_command))

    # Register Message Handler (for "AI" responses)
    # We filter out commands so they don't trigger the AI
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))

    print("Google Anti-Gravity Bot is starting...")
    application.run_polling()

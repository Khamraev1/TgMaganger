from telegram import Update
from telegram.ext import ContextTypes

async def funmode_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /funmode: Toggle sarcastic response mode.
    """
    current_mode = context.user_data.get('fun_mode', False)
    new_mode = not current_mode
    context.user_data['fun_mode'] = new_mode
    
    if new_mode:
        text = "😈 *Fun Mode ACTIVATED*\nPrepare for maximum sarcasm."
    else:
        text = "🤓 *Fun Mode DEACTIVATED*\nBack to serious science."
        
    await update.message.reply_text(text, parse_mode='Markdown')

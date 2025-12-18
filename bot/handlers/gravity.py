from telegram import Update
from telegram.ext import ContextTypes

async def antigravity_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /antigravity: Theoretical explanation.
    """
    text = (
        "🌌 *What is Anti-Gravity?*\n\n"
        "Theoretically, anti-gravity is the idea of creating a place or object that is free from the force of gravity.\n\n"
        "In fiction: Flying cars, floating cities.\n"
        "In reality: We can currently only *counteract* gravity (like with rockets or magnets), not turn it off.\n"
        "According to General Relativity, gravity isn't a force you can shield against—it's the curvature of spacetime itself! 🧠"
    )
    await update.message.reply_text(text, parse_mode='Markdown')

async def isitreel_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /isitreel: Satirical reality check.
    """
    text = (
        "🕵️ *Is Google Anti-Gravity Real?*\n\n"
        "**Short answer:** No.\n"
        "**Long answer:** If we had anti-gravity, I wouldn't be a Telegram bot. I'd be piloting a starship to Alpha Centauri.\n\n"
        "Google *did* have an Easter egg called 'Google Gravity', but that was just JavaScript, not physics."
    )
    await update.message.reply_text(text, parse_mode='Markdown')

async def physics_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /physics: Educational component.
    """
    text = (
        "🍎 *Gravity 101*\n\n"
        "Gravity is the force by which a planet or other body draws objects toward its center.\n\n"
        "**Fun Fact:** You are attracting the Earth just as much as it is attracting you! But since Earth is massive, you do the falling."
    )
    await update.message.reply_text(text, parse_mode='Markdown')

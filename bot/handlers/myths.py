from telegram import Update
from telegram.ext import ContextTypes
import random

async def myth_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /myth: Debunking random myths.
    """
    myths = [
        (
            "🛑 *Myth:* There is zero gravity in space.\n"
            "✅ *Fact:* There is plenty of gravity in space! Astronauts float because they are in *free fall* around the Earth, not because gravity is gone."
        ),
        (
            "🛑 *Myth:* If the Earth stopped spinning, we’d float away.\n"
            "✅ *Fact:* No, you’d still be stuck to the ground by gravity. But things would get very messy very quickly due to momentum!"
        ),
        (
            "🛑 *Myth:* Anti-gravity paint exists.\n"
            "✅ *Fact:* Only in H.G. Wells stories. No material has been found that blocks gravitational fields."
        )
    ]
    
    myth = random.choice(myths)
    await update.message.reply_text(myth, parse_mode='Markdown')

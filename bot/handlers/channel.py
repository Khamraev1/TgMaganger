from telegram import Update
from telegram.ext import ContextTypes
from bot.ai import broadcaster

# Default frequency in minutes
DEFAULT_FREQUENCY = 60

async def set_channel_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /setchannel <channel_id/username>: Set the channel for broadcasts.
    """
    if not context.args:
        await update.message.reply_text("Usage: /setchannel @channelname or -100xxxxxxx")
        return

    channel_id = context.args[0]
    # Store in bot_data to persist across restarts (if persistence was enabled, but fine for runtime now)
    context.bot_data['broadcast_channel'] = channel_id
    
    await update.message.reply_text(f"✅ Target channel set to: {channel_id}\nMake sure I'm an admin there!")

async def set_frequency_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /setfrequency <minutes>: Set the broadcast interval.
    """
    if not context.args:
        await update.message.reply_text(f"Usage: /setfrequency <minutes>\nCurrent: {context.bot_data.get('broadcast_freq', DEFAULT_FREQUENCY)} mins")
        return

    try:
        minutes = float(context.args[0])
        if minutes < 1:
            await update.message.reply_text("Minimum frequency is 1 minute.")
            return
            
        context.bot_data['broadcast_freq'] = minutes
        await update.message.reply_text(f"✅ Frequency set to every {minutes} minutes.\nRestart broadcast to apply.")
    except ValueError:
        await update.message.reply_text("Please provide a valid number.")

async def set_language_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /setlanguage <code>: Set the broadcast language.
    """
    if not context.args:
        current_lang = context.bot_data.get('broadcast_lang', 'en')
        await update.message.reply_text(f"Usage: /setlanguage <code (e.g. uz, es, fr)>\nCurrent: {current_lang}")
        return

    lang_code = context.args[0].lower()
    context.bot_data['broadcast_lang'] = lang_code
    await update.message.reply_text(f"✅ Language set to: {lang_code}\nFuture broadcasts will be translated!")

async def broadcast_job(context: ContextTypes.DEFAULT_TYPE):
    """
    The actual job that runs periodically.
    """
    channel_id = context.bot_data.get('broadcast_channel')
    if not channel_id:
        return

    lang = context.bot_data.get('broadcast_lang', 'en')
    content = broadcaster.get_random_broadcast_content(language=lang)
    
    try:
        await context.bot.send_message(chat_id=channel_id, text=content, parse_mode='Markdown')
    except Exception as e:
        print(f"Broadcast error: {e}")

async def start_broadcast_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /startbroadcast: Starts the recurring job.
    """
    channel_id = context.bot_data.get('broadcast_channel')
    if not channel_id:
        await update.message.reply_text("❌ No channel set. Use /setchannel first.")
        return

    frequency = context.bot_data.get('broadcast_freq', DEFAULT_FREQUENCY)
    interval_seconds = frequency * 60

    job_queue = context.job_queue
    
    # Remove existing jobs to avoid duplicates
    current_jobs = job_queue.get_jobs_by_name('gravity_broadcast')
    for job in current_jobs:
        job.schedule_removal()

    job_queue.run_repeating(broadcast_job, interval=interval_seconds, first=10, name='gravity_broadcast')
    
    await update.message.reply_text(f"🚀 Broadcasting started!\nChannel: {channel_id}\nFrequency: {frequency} mins")

async def stop_broadcast_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    /stopbroadcast: Stops the recurring job.
    """
    job_queue = context.job_queue
    current_jobs = job_queue.get_jobs_by_name('gravity_broadcast')
    
    if not current_jobs:
        await update.message.reply_text("Broadcasting is not active.")
        return

    for job in current_jobs:
        job.schedule_removal()
        
    await update.message.reply_text("🛑 Broadcasting stopped.")

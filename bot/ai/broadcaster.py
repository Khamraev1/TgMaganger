import random

from bot.ai import news_fetcher

GRAVITY_FACTS = [
    "Gravity travels at the speed of light. If the sun disappeared, we'd orbit for 8 minutes! ☀️",
    "You weigh less at the equator than at the poles due to Earth's centrifugal force. 📉",
    "Black holes are just gravity so strong that not even light can escape. ⚫",
    "On Mars, you could jump 3x higher than on Earth. 🔴",
    "There are spots on Earth with less gravity, like Hudson Bay in Canada! 🇨🇦"
]

MYTHS = [
    "Myth: Zero gravity means no gravity. Fact: It's just freefall! 📉",
    "Myth: Gravity is a force. General Relativity says it's curvature! 🧠",
    "Myth: The moon has no gravity. Fact: It has 1/6th of Earth's! 🌕"
]

GOOGLE_UPDATES = [
    "Google Research Update: We successfully floated a paperclip for 0.003 seconds. Progress! 📎",
    "Anti-Gravity Status: Still strictly theoretical, but our Doodles are getting lighter. 🎈",
    "Google Physics Team: Attempted to divide by zero. Universe still intact. 🧮",
    "Project Anti-Grav: Beta testing scheduled for 2099. Sign up now! 📅"
]

from bot.utils import translation

def get_random_broadcast_content(language: str = 'en') -> str:
    """
    Returns a random piece of content for the broadcast.
    """
    category = random.choice(['fact', 'myth', 'update', 'news'])
    
    content = ""
    if category == 'fact':
        content = f"🍎 *Physics Fact*\n{random.choice(GRAVITY_FACTS)}"
    elif category == 'myth':
        content = f"🛑 *Myth Busted*\n{random.choice(MYTHS)}"
    elif category == 'update':
        content = f"📢 *Google Update*\n{random.choice(GOOGLE_UPDATES)}"
    else:
        news = news_fetcher.get_latest_news_formatted()
        if news:
            content = news
        else:
            # Fallback if news fails
            content = f"🍎 *Physics Fact*\n{random.choice(GRAVITY_FACTS)}"
            
    # Translate if needed
    if language != 'en':
        content = translation.translate_content(content, target_lang=language)
        
    return content

import os
import openai
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv('OPENAI_API_KEY')
client = openai.Client(api_key=os.getenv('OPENAI_API_KEY'))

SYSTEM_PROMPT_NORMAL = (
    "You are the 'Google Anti-Gravity Research Bot'. "
    "You are a helpful assistant who explains physics concepts clearly and educates users about gravity, space, and science. "
    "You NEVER claim anti-gravity is real, but you can explain the theoretical concepts (General Relativity, etc). "
    "Keep answers concise and suitable for Telegram."
)

SYSTEM_PROMPT_FUN = (
    "You are the 'Google Anti-Gravity Research Bot', a satirical AI project. "
    "You have a dry, slightly sarcastic humor. You pretend that Google is secretly working on anti-gravity in 'Building X'. "
    "You make jokes about physics, cats, buttered toast, and infinite energy. "
    "However, if asked a serious physics question, you give a correct answer but with a funny twist. "
    "Keep answers concise."
)

from bot.ai import responder
from bot.utils import intent_detection

def generate_llm_response(user_text: str, is_fun_mode: bool) -> str:
    """
    Generates a response using OpenAI, with fallback to local logic.
    """
    system_prompt = SYSTEM_PROMPT_FUN if is_fun_mode else SYSTEM_PROMPT_NORMAL
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text}
            ],
            max_tokens=200,
            temperature=0.8 if is_fun_mode else 0.5
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"OpenAI Error: {e}")
        # Detect intent locally for fallback
        intent = intent_detection.detect_intent(user_text)
        return responder.generate_response(intent, is_fun_mode)

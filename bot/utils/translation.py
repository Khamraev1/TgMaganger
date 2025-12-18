from deep_translator import GoogleTranslator

def translate_content(text: str, target_lang: str = 'en') -> str:
    """
    Translates text to the target language.
    """
    if target_lang == 'en':
        return text
        
    try:
        translator = GoogleTranslator(source='auto', target=target_lang)
        return translator.translate(text)
    except Exception as e:
        print(f"Translation Error: {e}")
        return text

import re

def detect_intent(text: str) -> str:
    """
    Classifies user text into intents.
    """
    text = text.lower()
    
    if re.search(r'(how to|make|build).*anti\s?gravity', text):
        return 'how_to_make'
    
    if re.search(r'(google|secret|hidden).*tech', text):
        return 'google_secret'
    
    if re.search(r'(nasa|government|hide|cover up)', text):
        return 'conspiracy'
        
    if re.search(r'(big bang|universe|creation)', text):
        return 'big_bang'
        
    if re.search(r'^\s*@[\w_]+', text):
        return 'potential_channel'

    if re.search(r'(hello|hi|hey)', text):
        return 'greeting'
        
    return 'unknown'

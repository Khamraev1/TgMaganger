def generate_response(intent: str, is_fun_mode: bool) -> str:
    """
    Generates a response based on intent and mode.
    """
    if intent == 'how_to_make':
        if is_fun_mode:
            return "Step 1: Buy 5000 cats.\nStep 2: Tape buttered toast to their backs.\nStep 3: Drop them.\nInfinite energy achieved. 🐱🍞"
        else:
            return "Currently, creating 'anti-gravity' violates our understanding of physics. You'd need negative mass, which we haven't found yet."

    if intent == 'google_secret':
        if is_fun_mode:
            return "Shhh. If I told you, Sergey Brin would have to delete me."
        else:
            return "Google X has many ambitious projects (like Waymo and Loon), but anti-gravity isn't one of them... officially."

    if intent == 'conspiracy':
        if is_fun_mode:
            return "Yes, the lizard people use it to float their saucers. You caught us. 🦎"
        else:
            return "Extraordinary claims require extraordinary evidence. So far, there's no evidence of hidden anti-gravity tech."

    if intent == 'big_bang':
        return "The Big Bang wasn't an explosion *in* space, it was an explosion *of* space! Mind blown? 🤯"

    if intent == 'potential_channel':
        return "That looks like a channel name! To set it as the broadcast target, please use the command:\n\n`/setchannel " + intent + "`"

    if intent == 'greeting':
        return "Hello! Ready to talk physics?"

    # Default fallback
    if is_fun_mode:
        return "I'm not sure what that means, but I assume it involves more buttered toast."
    else:
        return "I didn't quite catch that. Try asking about gravity, myths, or Google research."

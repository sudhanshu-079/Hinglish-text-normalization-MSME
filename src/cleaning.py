import re

def clean_text(text):
    """
    Clean the text: lowercase, remove fillers, normalize whitespace.
    """
    # Lowercase
    text = text.lower()
    
    # Remove fillers
    fillers = ['uh', 'um', 'hmm', 'ah', 'er']
    for filler in fillers:
        text = re.sub(r'\b' + re.escape(filler) + r'\b', '', text)
    
    # Normalize whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text
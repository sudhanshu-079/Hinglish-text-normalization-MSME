import re

def normalize_spelling(text):
    """
    Normalize spelling using rule-based mappings.
    """
    spelling_dict = {
        'hn': 'haan',
        'h': 'hai',
        'ok': 'okay',
        'pls': 'please'
    }
    
    for abbr, full in spelling_dict.items():
        text = re.sub(r'\b' + re.escape(abbr) + r'\b', full, text)
    
    return text

def normalize_phonetic(tokens):
    """
    Apply phonetic normalization to tokens.
    """
    phonetic_map = {
        "hu": "hoo",
        "ho": "hoo",
        "abhi": "abhee",
        "bahar": "baahar",
        "bhai": "bhaee",
        "kro": "karo",
        "yr": "yaar"
    }
    
    return [phonetic_map.get(token, token) for token in tokens]
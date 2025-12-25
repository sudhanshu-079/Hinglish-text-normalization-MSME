import re

def normalize_numbers(text):
    """
    Normalize Hindi number words to digits.
    Basic replacement for single words.
    """
    num_dict = {
        'ek': '1', 'do': '2', 'teen': '3', 'chaar': '4', 'paanch': '5',
        'che': '6', 'saat': '7', 'aath': '8', 'nau': '9', 'dus': '10',
        'sau': '100', 'hazaar': '1000'
    }
    
    for hindi, digit in num_dict.items():
        text = re.sub(r'\b' + re.escape(hindi) + r'\b', digit, text)
    
    return text
import re

def normalize_business(text):
    """
    Normalize business terms.
    """
    business_dict = {
        'rupaye': '₹',
        'rupees': '₹',
        'rs': '₹'
    }
    
    for term, norm in business_dict.items():
        text = re.sub(r'\b' + re.escape(term) + r'\b', norm, text)
    
    return text
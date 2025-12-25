import re

def add_punctuation(text):
    """
    Add sentence capitalization and basic punctuation.
    """
    # Split into sentences
    sentences = re.split(r'([.!?])', text)
    new_text = ''
    for i in range(0, len(sentences) - 1, 2):
        sent = sentences[i].strip()
        if sent:
            sent = sent[0].upper() + sent[1:] if len(sent) > 0 else ''
        punct = sentences[i + 1]
        new_text += sent + punct + ' '
    
    # Last part
    last = sentences[-1].strip()
    if last:
        last = last[0].upper() + last[1:] if len(last) > 0 else ''
        new_text += last + '.'
    
    return new_text.strip()
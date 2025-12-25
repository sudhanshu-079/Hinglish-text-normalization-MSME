import nltk

def tokenize(text):
    """
    Tokenize the text into words, Hinglish-friendly.
    """
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        nltk.download('punkt', quiet=True)
    
    return nltk.word_tokenize(text)
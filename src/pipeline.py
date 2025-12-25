from .cleaning import clean_text
from .spelling_normalizer import normalize_spelling, normalize_phonetic
from .number_normalizer import normalize_numbers
from .business_terms import normalize_business
from .punctuation import add_punctuation
from .tokenizer import tokenize

def normalize_text(raw_text):
    """
    Apply all normalization steps sequentially.
    """
    text = clean_text(raw_text)
    tokens = tokenize(text)
    tokens = normalize_phonetic(tokens)
    text = ' '.join(tokens)
    text = normalize_spelling(text)
    text = normalize_numbers(text)
    text = normalize_business(text)
    text = add_punctuation(text)
    return text
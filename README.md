# Hinglish Text Normalization for MSMEs

## Project Overview
This project implements a rule-based NLP pipeline for normalizing Hinglish (Hindi-English mix) Automatic Speech Recognition (ASR) text. The goal is to convert raw, noisy ASR output into clean, readable, and business-ready text suitable for Micro, Small, and Medium Enterprises (MSMEs).

A Streamlit web application is also provided for easy interaction, allowing users to input text or record audio for real-time normalization.

## Dataset Description
The project uses CSV datasets containing Hinglish text normalization examples:
- `data/train.csv`: Training data with raw Hinglish text and normalized versions
- `data/test.csv`: Test data for evaluation
- `data/norm.csv`: Additional normalization examples

Each CSV file contains columns for raw ASR text and their manually normalized counterparts.

## NLP Techniques Used
- **Text Cleaning**: Remove fillers, normalize whitespace, lowercase conversion
- **Tokenization**: Word-level tokenization using NLTK
- **Phonetic Normalization**: Convert phonetic spellings to standard Hindi/English (e.g., 'hoo' → 'ho')
- **Spelling Normalization**: Rule-based abbreviation expansion (e.g., 'hn' → 'haan')
- **Number Normalization**: Convert Hindi numerals to digits (e.g., 'do' → '2')
- **Business Term Standardization**: Normalize currency symbols (e.g., 'rupees' → '₹')
- **Punctuation & Capitalization**: Add sentence capitalization and basic punctuation

## MSME Use Cases
- Invoice processing from voice inputs
- Customer service chatbots
- Voice-to-text business documentation
- Multilingual business communication
- Automated data entry from speech
- Real-time text correction for business communications

## Features
- **Command-line Interface**: Process batches of text via `main.py`
- **Web Interface**: Interactive Streamlit app for single inputs
- **Dual Input Support**: Accept both text and audio inputs
- **Audio Transcription**: Convert speech to text using Google Speech Recognition
- **Instant Normalization**: Real-time processing and display
- **Result Logging**: Automatic saving of all inputs and outputs to CSV

## Dependencies
- pandas: Data manipulation
- regex: Advanced regular expressions
- nltk: Natural Language Toolkit for tokenization
- streamlit: Web application framework
- SpeechRecognition: Audio transcription

## Installation

1. Clone or download the project
2. Create a virtual environment (recommended):
   ```
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - Linux/Mac: `source .venv/bin/activate`
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## How to Run the Project

### Command-line Version
1. Run the main script:
   ```
   python main.py
   ```
   This will:
   - Display sample normalizations
   - Print evaluation metrics on the test set

### Web Application
1. Run the Streamlit app:
   ```
   streamlit run app.py
   ```
2. Open your browser to `http://localhost:8501`
3. Enter text or record audio, then click "Normalize"
4. View instant results and check `results.csv` for logged outputs

## Project Structure
```
hinglish_text_normalization/
├── data/
│   ├── train.csv
│   ├── test.csv
│   └── norm.csv
├── src/
│   ├── data_loader.py
│   ├── cleaning.py
│   ├── tokenizer.py
│   ├── spelling_normalizer.py
│   ├── number_normalizer.py
│   ├── business_terms.py
│   ├── punctuation.py
│   ├── pipeline.py
│   └── evaluate.py
├── main.py
├── app.py
├── requirements.txt
├── results.csv
└── README.md
```

## Modules Description
- `data_loader.py`: Loads and preprocesses CSV datasets
- `cleaning.py`: Text cleaning and preprocessing
- `tokenizer.py`: Word tokenization
- `spelling_normalizer.py`: Spelling correction and abbreviation expansion
- `number_normalizer.py`: Hindi numeral to digit conversion
- `business_terms.py`: Business-specific term normalization
- `punctuation.py`: Punctuation and capitalization rules
- `pipeline.py`: Main normalization pipeline orchestrator
- `evaluate.py`: Evaluation metrics and testing
- `main.py`: Command-line interface for batch processing
- `app.py`: Streamlit web application

## Evaluation Metrics
The project evaluates performance using:
- Exact Match Accuracy: Percentage of perfectly normalized sentences
- Token-level Accuracy: Accuracy at individual word level
- Average Token Overlap Ratio: Semantic similarity measure
- Average Word Error Rate (WER): Standard NLP evaluation metric

## Limitations & Future Scope
- Current number normalization handles single words; phrase parsing (e.g., "do hazaar") needs enhancement
- Punctuation rules are basic; advanced sentence boundary detection could improve results
- Audio transcription depends on internet connection for Google API
- No handling of complex code-switching beyond simple rules
- Future enhancements:
  - Integrate with local ASR systems
  - Add more business domains and languages
  - Improve number parsing with context awareness
  - Add user feedback loop for continuous improvement
  - Implement machine learning models for better accuracy

## Contributing
Feel free to contribute by:
- Adding new normalization rules
- Improving existing modules
- Expanding test coverage
- Enhancing the web interface

## License
This project is open-source. Please check individual dependencies for their licenses.
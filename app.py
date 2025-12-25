import streamlit as st
import speech_recognition as sr
import io
import csv
import os
import datetime
from src.pipeline import normalize_text

def transcribe_audio(audio_bytes):
    r = sr.Recognizer()
    try:
        with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
            audio = r.record(source)
        text = r.recognize_google(audio)
        return text
    except Exception as e:
        st.error(f"Transcription failed: {e}")
        return None

st.title("Hinglish Text Normalizer")

st.write("Enter text or record audio to normalize Hinglish text.")

text_input = st.text_area("Enter text to normalize:", height=100)

audio_input = st.audio_input("Record audio to transcribe and normalize:")

if st.button("Normalize"):
    input_text = text_input.strip()
    transcribed_text = None

    if audio_input is not None:
        st.write("Processing audio...")
        audio_bytes = audio_input.read()
        transcribed_text = transcribe_audio(audio_bytes)
        if transcribed_text:
            st.write(f"Transcribed text: {transcribed_text}")
            input_text = transcribed_text
        else:
            st.error("Could not transcribe the audio. Please try again or use text input.")

    if input_text:
        normalized = normalize_text(input_text)
        st.subheader("Normalized Output:")
        st.write(normalized)

        # Save to CSV
        file_exists = os.path.isfile('results.csv')
        with open('results.csv', 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(['Input Text', 'Normalized Text', 'Timestamp'])
            writer.writerow([input_text, normalized, datetime.datetime.now().isoformat()])

        st.success("Result saved to results.csv")
    else:
        st.warning("Please provide text input or record audio.")
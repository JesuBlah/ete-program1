

# app.py

# NEW: Add SSL certificate fix at the very top of the script
import ssl
import certifi
ssl._create_default_https_context = lambda: ssl.create_default_context(cafile=certifi.where())

import streamlit as st
from modules.ner import perform_ner
from modules.summarizer import summarize_text
from modules.translator import perform_translation

# --- Page Configuration ---
st.set_page_config(
    page_title="NLP Suite 🚀",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Sidebar ---
with st.sidebar:
    st.title("🚀 NLP Suite")
    st.markdown("Choose an NLP task from the options below.")
    
    app_mode = st.selectbox(
        "Select Task",
        ["Named Entity Recognition", "Text Summarization", "Language Translation"]
    )
    st.markdown("---")
    st.info("This app demonstrates three common NLP tasks using Streamlit, spaCy, and Hugging Face Transformers.")

# --- Main Content ---

# NER Section
if app_mode == "Named Entity Recognition":
    st.title("Named Entity Recognition (NER)")
    st.markdown("Identify and categorize key information (entities) in text, such as names, places, and organizations.")
    
    default_text_ner = f"Apple Inc. is planning to open a new store in Bengaluru, India. Tim Cook announced this on September 6, 2025."
    text_input_ner = st.text_area("Enter text for NER analysis:", value=default_text_ner, height=150)
    
    if st.button("Analyze Entities"):
        if text_input_ner:
            perform_ner(text_input_ner)
        else:
            st.warning("Please enter some text to analyze.")

# Summarization Section
elif app_mode == "Text Summarization":
    st.title("Text Summarization")
    st.markdown("Condense a long piece of text into a shorter version, capturing the main points.")

    default_text_summary = """
    Streamlit is an open-source app framework for Machine Learning and Data Science teams. 
    It lets you create beautiful, custom web apps in minutes, all in Python. 
    You don't need any front-end experience.
    """
    text_input_summary = st.text_area("Enter text to summarize:", value=default_text_summary, height=250)
    
    col1, col2 = st.columns(2)
    with col1:
        min_length = st.slider("Minimum summary length", 30, 150, 30)
    with col2:
        max_length = st.slider("Maximum summary length", 50, 300, 100)

    if st.button("Generate Summary"):
        if text_input_summary:
            summarize_text(text_input_summary, min_length, max_length)
        else:
            st.warning("Please enter some text to summarize.")

# Language Translation Section
elif app_mode == "Language Translation":
    st.title("Language Translation")
    st.markdown("Translate text from English to French or Hindi.")

    target_language_option = st.selectbox(
        "Select Target Language",
        ("French 🇫🇷", "Hindi (हिन्दी) 🇮🇳")
    )
    
    default_text_translate = "Hello from Bengaluru! The weather is lovely today."
    text_input_translate = st.text_area("Enter English text to translate:", value=default_text_translate, height=150)
    
    if st.button(f"Translate to {target_language_option.split(' ')[0]}"):
        if text_input_translate:
            lang_key = target_language_option.split(' ')[0]
            perform_translation(text_input_translate, lang_key)
        else:
            st.warning("Please enter some text to translate.")
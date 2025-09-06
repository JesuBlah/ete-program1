# modules/translator.py

import streamlit as st
from transformers import pipeline

@st.cache_resource
def load_translation_models():
    """
    Loads and caches all translation models. Returns a dictionary of pipelines.
    """
    st.info("Loading translation models... (This may take a moment on first run)")
    # Load English to French model
    translator_fr = pipeline("translation_en_to_fr", model="Helsinki-NLP/opus-mt-en-fr")
    # Load English to Hindi model
    translator_hi = pipeline("translation_en_to_hi", model="Helsinki-NLP/opus-mt-en-hi")
    
    return {"French": translator_fr, "Hindi": translator_hi}

def perform_translation(text, target_language):
    """
    Translates the given English text to the selected target language.
    """
    st.header(f"Translation to {target_language}")

    if not text.strip():
        st.warning("Please enter some text to translate.")
        return

    try:
        # Load all models (will be fetched from cache after first run)
        models = load_translation_models()
        
        # Select the correct model from the dictionary
        translator = models.get(target_language)
        
        if not translator:
            st.error(f"Translation model for {target_language} not found.")
            return

        # Generate translation
        with st.spinner("Translating text..."):
            translation = translator(text)
        
        # Display the translation
        st.subheader(f"Translated Text ({target_language})")
        st.success(translation[0]['translation_text'])

    except Exception as e:
        st.error(f"An error occurred during translation: {e}")
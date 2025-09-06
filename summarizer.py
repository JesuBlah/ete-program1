
# modules/summarizer.py

import streamlit as st
from transformers import pipeline

# Use st.cache_resource to load the model only once
@st.cache_resource
def load_summarizer():
    """Loads the summarization pipeline and caches it."""
    model_name = "sshleifer/distilbart-cnn-12-6"
    st.info(f"Loading summarization model: '{model_name}'... (This may take a moment on first run)")
    return pipeline("summarization", model=model_name)

def summarize_text(text, min_length, max_length):
    """
    Summarizes the given text using a pre-trained model.
    """
    st.header("Text Summarization")
    
    if len(text.split()) < min_length * 2:
        st.warning("The input text is too short to be meaningfully summarized with the current settings.")
        return

    try:
        summarizer = load_summarizer()
        
        # Generate summary
        with st.spinner("Generating summary... Please wait."):
            summary = summarizer(text, max_length=max_length, min_length=min_length, do_sample=False)
        
        # Display the summary
        st.subheader("Summary")
        st.success(summary[0]['summary_text'])

    except Exception as e:
        st.error(f"An error occurred during summarization: {e}")
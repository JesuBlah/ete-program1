# modules/ner.py

import streamlit as st
import spacy
from spacy_streamlit import visualize_ner

# Use st.cache_resource to load the model only once
@st.cache_resource
def load_spacy_model(model_name):
    """Loads the spaCy model and caches it."""
    try:
        return spacy.load(model_name)
    except OSError:
        st.error(f"Model '{model_name}' not found. Please run 'python -m spacy download {model_name}'")
        return None

def perform_ner(text):
    """
    Performs Named Entity Recognition on the given text and visualizes the output.
    """
    st.header("Named Entity Recognition (NER)")
    
    # Load the spaCy model
    nlp = load_spacy_model("en_core_web_sm")

    if nlp:
        # Process the text with the model
        doc = nlp(text)
        
        # Visualize the entities
        st.info("Visualizing recognized entities and their labels below.")
        visualize_ner(doc, labels=nlp.get_pipe("ner").labels, title="", show_table=False)
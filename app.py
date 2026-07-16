import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translator", page_icon="🌍")

st.title("🌍 Language Translation Tool")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Russian": "ru",
    "Portuguese": "pt",
    "Italian": "it"
}

text = st.text_area("Enter text")

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("From", languages.keys())

with col2:
    target = st.selectbox("To", languages.keys())

if st.button("Translate"):
    if text.strip():
        translated = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        ).translate(text)

        st.success("Translation")
        st.write(translated)
    else:
        st.warning("Please enter text.")

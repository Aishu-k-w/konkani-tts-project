import streamlit as st
from csv_translator import load_translations, translate_to_konkani
from TTS.api import TTS
import tempfile
import os
import hashlib

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="Konkani TTS", layout="centered")
st.title("🗣️ English → Konkani Speech System")

# =========================
# LOAD TRANSLATIONS (CACHE)
# =========================
@st.cache_data
def load_data():
    return load_translations("translation_pairs.csv")

translations, _ = load_data()

# =========================
# LOAD MODEL (CACHE)
# =========================
@st.cache_resource
def load_tts():
    return TTS("tts_models/multilingual/multi-dataset/xtts_v2")

st.write("🔄 Loading model... (only first time)")
tts = load_tts()
st.success("✅ Model ready")

# =========================
# AUDIO CACHE FUNCTION
# =========================
def get_audio_cache_path(text):
    if not os.path.exists("cache"):
        os.makedirs("cache")
    filename = hashlib.md5(text.encode()).hexdigest()
    return f"cache/{filename}.wav"

# =========================
# INPUT
# =========================
text = st.text_input("Enter English text")

# =========================
# GENERATE BUTTON
# =========================
if st.button("Generate Speech"):

    if text.strip() == "":
        st.warning("Please enter text")
        st.stop()

    # 🚀 Limit long inputs (speed)
    if len(text.split()) > 12:
        st.warning("Please enter shorter text for faster output")
        st.stop()

    # =========================
    # TRANSLATION
    # =========================
    konkani_text = translate_to_konkani(text, translations)

    if not konkani_text:
        st.warning("No match found. Try a similar sentence.")
        st.stop()

    st.success(f"Konkani: {konkani_text}")

    # =========================
    # AUDIO CACHE CHECK
    # =========================
    audio_path = get_audio_cache_path(konkani_text)

    if os.path.exists(audio_path):
        st.info("⚡ Playing cached audio")
        st.audio(audio_path)
    else:
        with st.spinner("Generating speech... ⏳"):
            tts.tts_to_file(
                text=konkani_text,
                speaker_wav="dataset/wavs/konkani_001.wav",  # use best sample
                language="hi",
                file_path=audio_path
            )

        st.success("✅ Audio generated")
        st.audio(audio_path)
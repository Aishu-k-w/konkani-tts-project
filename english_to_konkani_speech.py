from csv_translator import load_translations, translate_to_konkani
from TTS.api import TTS

# Load dataset
translations, _ = load_translations("translation_pairs.csv")

# Load TTS
tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

print("=== English → Konkani Speech System ===")

while True:
    text = input("\nEnter English text (or type 'exit'): ")

    if text.lower() == "exit":
        break

    konkani_text = translate_to_konkani(text, translations)

    if konkani_text:
        print("Konkani:", konkani_text)
    else:
        print("No exact match found → using closest match")

        # fallback: pick closest
        konkani_text = translate_to_konkani(text, translations)

        if not konkani_text:
            print("Still not found. Please try a simpler sentence.")
            continue

    tts.tts_to_file(
    text=konkani_text,
    speaker_wav=[
        "dataset/wavs/konkani_001.wav",
        "dataset/wavs/konkani_050.wav",
        "dataset/wavs/konkani_120.wav"
    ],
    language="hi",
    file_path="output.wav"
    )

    print("Audio saved as output.wav")
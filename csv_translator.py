import csv
import re
from difflib import get_close_matches

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)  # remove punctuation
    return text.strip()

def load_translations(csv_file):
    translations = {}
    original_map = {}

    with open(csv_file, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            eng = clean_text(row[0])
            kon = row[1].strip()

            translations[eng] = kon
            original_map[eng] = row[0]

    return translations, original_map


def translate_to_konkani(text, translations):
    cleaned = clean_text(text)

    # exact match
    if cleaned in translations:
        return translations[cleaned]

    # fuzzy match
    matches = get_close_matches(cleaned, translations.keys(), n=1, cutoff=0.6)

    if matches:
        return translations[matches[0]]

    return None
import os

# 🔥 FORCE OFFLINE MODE (fix freeze issue)
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["HF_DATASETS_OFFLINE"] = "1"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

import pandas as pd
import torch
from transformers import T5Tokenizer, T5ForConditionalGeneration, AdamW

# =========================
# STEP 1: LOAD DATASET
# =========================
print("Loading dataset...")

df = pd.read_csv("train_data.csv")

print("Dataset loaded:", len(df), "rows")

# =========================
# STEP 2: LOAD MODEL (OFFLINE)
# =========================
print("\nLoading tokenizer (offline)...")
tokenizer = T5Tokenizer.from_pretrained("t5-small", local_files_only=True)
print("Tokenizer loaded ✅")

print("Loading model (offline)...")
model = T5ForConditionalGeneration.from_pretrained("t5-small", local_files_only=True)
print("Model loaded ✅")

# =========================
# STEP 3: DEVICE SETUP
# =========================
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)

print("Using device:", device)

# =========================
# STEP 4: TRAINING SETUP
# =========================
optimizer = AdamW(model.parameters(), lr=5e-5)
EPOCHS = 3

print("\n🚀 Starting training...\n")

# =========================
# STEP 5: TRAIN LOOP
# =========================
for epoch in range(EPOCHS):
    print(f"\nEpoch {epoch+1}/{EPOCHS}")

    total_loss = 0

    for i, row in df.iterrows():
        input_text = row["input_text"]
        target_text = row["target_text"]

        inputs = tokenizer(
            input_text,
            return_tensors="pt",
            padding=True,
            truncation=True
        ).to(device)

        labels = tokenizer(
            target_text,
            return_tensors="pt",
            padding=True,
            truncation=True
        ).input_ids.to(device)

        outputs = model(**inputs, labels=labels)
        loss = outputs.loss

        loss.backward()
        optimizer.step()
        optimizer.zero_grad()

        total_loss += loss.item()

        if i % 50 == 0:
            print(f"Step {i} | Loss: {loss.item():.4f}")

    print(f"Epoch {epoch+1} Total Loss: {total_loss:.4f}")

# =========================
# STEP 6: SAVE MODEL
# =========================
model.save_pretrained("translator_model")
tokenizer.save_pretrained("translator_model")

print("\n✅ Training complete!")
print("Model saved in 'translator_model'")
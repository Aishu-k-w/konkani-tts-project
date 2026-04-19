import pandas as pd

df = pd.read_csv("translation_pairs.csv")

inputs = []
targets = []

for _, row in df.iterrows():
    eng = str(row[0])
    kon = str(row[1])

    inputs.append(f"translate English to Konkani: {eng}")
    targets.append(kon)

new_df = pd.DataFrame({
    "input_text": inputs,
    "target_text": targets
})

new_df.to_csv("train_data.csv", index=False)

print("Dataset prepared!")
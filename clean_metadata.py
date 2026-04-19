input_file = "dataset/metadata_fixed.csv"
output_file = "dataset/metadata_final.csv"

def clean(text):
    text = text.replace('"', '')      # remove quotes
    text = text.replace(',', '')     # remove commas ✅
    text = text.strip()
    return text

with open(input_file, "r", encoding="utf-8") as f, open(output_file, "w", encoding="utf-8") as out:
    for line in f:
        parts = line.strip().split("|")
        
        if len(parts) != 3:
            continue
        
        file, t1, t2 = parts
        
        t1 = clean(t1)
        t2 = clean(t2)

        out.write(f"{file}|{t1}|{t2}\n")

print("✅ FINAL CLEAN FILE READY: metadata_final.csv")
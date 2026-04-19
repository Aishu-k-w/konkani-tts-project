input_file = r"C:\Users\Aishwarya\konkani_tts_project\dataset\metadata_clean.csv"
output_file = r"C:\Users\Aishwarya\konkani_tts_project\dataset\metadata_fixed.csv"

with open(input_file, "r", encoding="utf-8") as infile:
    lines = infile.readlines()

print("Lines found:", len(lines))

with open(output_file, "w", encoding="utf-8") as outfile:
    for line in lines:
        parts = line.strip().split("|")

        if len(parts) >= 2:
            filename = parts[0]
            text = parts[1]

            outfile.write(f"{filename}|{text}|{text}\n")

print("Metadata fixed successfully.")
print("Output file:", output_file)
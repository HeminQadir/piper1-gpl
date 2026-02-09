# main_script.py
from phonemizer_hemin import phonemize_sorani
import pandas as pd

# Paths
input_csv = "output_text_a.csv"              # Your original CSV
output_csv = "kurdish_text_phonemized.csv"  # Where you want to save the result


df = pd.read_csv(input_csv, sep="|", header=None, names=["wav", "text"])

# PHONEMIZE — phonemes only
df["phonemes"] = df["text"].apply(phonemize_sorani)

# OPTIONAL: drop original text if you want clean ASR input
df = df[["wav", "phonemes"]]

df.to_csv(output_csv, sep="|", index=False, encoding="utf-8")

print("✅ Done. Phoneme-only CSV saved.")

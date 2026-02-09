import csv 

#input_file = "/mnt/gigant1TB/Linux_Desktop/Aspensys/TTS_V2/ourset/metadata_val.csv"
input_file = "/mnt/gigant1TB/Linux_Desktop/Aspensys/TTS_V2/ourset/metadata.csv"
output_file_1 = "output_text_a.csv"
output_file_2 = "output_text_b.csv"

with open(input_file, "r", encoding="utf-8") as fin, \
     open(output_file_1, "w", encoding="utf-8", newline="") as fout1, \
     open(output_file_2, "w", encoding="utf-8", newline="") as fout2:

    writer1 = csv.writer(fout1, delimiter="|")
    writer2 = csv.writer(fout2, delimiter="|")

    for line in fin:
        line = line.strip()
        if not line:
            continue

        parts = line.split("|")
        if len(parts) != 3:
            continue  # skip malformed lines

        utt_id, text_a, text_b = parts
        utt_wav = f"{utt_id}.wav"

        writer1.writerow([utt_wav, text_a.strip()])
        writer2.writerow([utt_wav, text_b.strip()])

print("Done ✔ CSV files created.")

import wave
import os
import psutil
from piper import PiperVoice
from phonemizer_hemin import phonemize_sorani

def ram_mb():
    """Return current process RAM usage in MB (RSS)."""
    return psutil.Process(os.getpid()).memory_info().rss / (1024 ** 2)

print("\n========== RAM USAGE ANALYSIS (PIPER) ==========\n")

# 1. Baseline (Python + imports only)
ram_start = ram_mb()
print(f"[1] RAM at start (Python + imports only): {ram_start:.2f} MB")

# 2. Load Piper model
voice = PiperVoice.load("/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756.onnx")
ram_after_load = ram_mb()

model_load_ram = ram_after_load - ram_start
print(f"[2] RAM after loading Piper model: {ram_after_load:.2f} MB")
print(f"    → Model loading requires: {model_load_ram:.2f} MB\n")

# 3. Synthesis (inference / employment)
with wave.open("test.wav", "wb") as wav_file:
    text = "وەزارەتی کارەبا: هاوبەشان کارەبای زیاتریان بەکارهێناوە بۆیە پارەی زیاتریان بۆ هاتووەتەوە"
    phonemized_text = phonemize_sorani(text)

    ram_before_synth = ram_mb()
    print(f"[3] RAM before TTS employment (model already loaded): {ram_before_synth:.2f} MB")

    voice.synthesize_wav(phonemized_text, wav_file)

    ram_after_synth = ram_mb()
    inference_ram = ram_after_synth - ram_after_load

    print(f"[4] RAM after TTS employment: {ram_after_synth:.2f} MB")
    print(f"    → Inference (employment) requires extra: {inference_ram:.2f} MB\n")

print("========== SUMMARY ==========")
print(f"✔ Model load RAM:        {model_load_ram:.2f} MB")
print(f"✔ Inference extra RAM:   {inference_ram:.2f} MB")
print(f"✔ Total required RAM:   {ram_after_synth:.2f} MB")
print("==============================================\n")

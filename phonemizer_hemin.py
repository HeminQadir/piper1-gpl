import re

# =========================
# 1. BASIC NUMBER UNITS
# =========================

UNITS = ["", "یەک", "دوو", "سێ", "چوار", "پێنج", "شەش", "حەوت", "هەشت", "نۆ"]
TENS = ["", "دە", "بیست", "سی", "چل", "پەنجا", "شەست", "حەفتا", "هەشتا", "نەوەد"]
HUNDREDS = ["", "سەد", "دووسەد", "سێسەد", "چوارسەد", "پێنجسەد", "شەشسەد", "حەوتسەد", "هەشتسەد", "نۆسەد"]

# Scales for large numbers
SCALES = ["", "هەزار", "ملیۆن", "ملیارد", "تریلیۆن"]

# =========================
# 2. NUMBER TO WORDS FUNCTION
# =========================

def three_digit_to_words(n):
    """Convert a number 0-999 to Kurdish words."""
    words = []
    n = int(n)
    if n == 0:
        return ""
    
    # Hundreds
    h = n // 100
    if h > 0:
        words.append(HUNDREDS[h])
    n %= 100
    
    # Tens
    if n >= 20:
        t = n // 10
        words.append(TENS[t])
        n %= 10
    elif n >= 10:
        if n == 10:
            words.append("دە")
        else:
            words.append("دە و " + UNITS[n-10])
        n = 0
    
    # Units
    if n > 0:
        if words:
            words.append("و")
        words.append(UNITS[n])
    
    return " ".join(words).strip()


def number_to_sorani_words(n):
    """Convert any integer n to Sorani Kurdish words."""
    n = int(n)
    if n == 0:
        return "سفر"
    
    words = []
    str_n = str(n)[::-1]  # Reverse for grouping
    chunks = [str_n[i:i+3][::-1] for i in range(0, len(str_n), 3)]
    
    for i, chunk in enumerate(chunks):
        num = int(chunk)
        if num == 0:
            continue
        chunk_words = three_digit_to_words(num)
        scale = SCALES[i] if i < len(SCALES) else ""
        if scale:
            chunk_words += " " + scale
        words.append(chunk_words)
    
    # Reverse back to correct order
    words = words[::-1]
    
    # Insert "و" between non-empty chunks
    final_words = []
    for idx, w in enumerate(words):
        if w:
            if final_words:
                final_words.append("و")
            final_words.append(w)
    
    return " ".join(final_words)


# =========================
# 3. NORMALIZE NUMBERS IN TEXT
# =========================

ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"
LATIN_DIGITS = "0123456789"

def normalize_numbers(text):
    # Arabic → Latin digits
    for a, l in zip(ARABIC_DIGITS, LATIN_DIGITS):
        text = text.replace(a, l)
    
    # Replace numbers with words
    def repl(match):
        num = int(match.group())
        return number_to_sorani_words(num)
    
    return re.sub(r"\d+", repl, text)


# =========================
# 4. PHONEME MAPPING
# =========================
PHONEME_MAP = {
    # Standard Kurdish letters
    "ا": "a", "ە": "æ", "ب": "b", "پ": "p", "ت": "t",
    "ج": "ɧ", "چ": "ʦ", "ح": "ħ", "خ": "x", "د": "d",
    "ر": "r", "ڕ": "ʀ", "ز": "z", "ژ": "ʒ", "س": "s",
    "ش": "ʃ", "ع": "ʕ", "غ": "ɣ", "ف": "f", "ڤ": "v",
    "ق": "q", "ک": "k", "گ": "g", "ل": "l", "ڵ": "ɫ",
    "م": "m", "ن": "n", "ه": "h", "و": "u", "ۆ": "o",
    "ی": "i", "ێ": "e", "ء": "ɶ", "ي‌": "i", "ئ": "ɶ",
    "ـ" : "", "." : ".", "؟": "?", "؛":";", "،" : ",",
    "!" : "!", ":" : ":", "ھ" : "h",   # zero-width non-joiner

    # Additional Arabic letters
    "ث": "θ", "ذ": "ð", "ض": "D", "ص": "s", "ظ": "Z",
    "ط": "tt", "ؤ": "Au", "إ": "Ai", "أ": "a", "آ": "aː",
    "ة": "t", "ك": "k", "ي": "i", "ى": "i",
}

PUNCTUATION = ".,!?؛،:"


# =========================
# 5. PHONEMIZER
# =========================
def phonemize_sorani(text):
    text = normalize_numbers(text)
    text = text.strip()
    
    output = []
    for char in text:
        if char in PHONEME_MAP:
            output.append(PHONEME_MAP[char])
        #elif char in PUNCTUATION:
        #    output.append(" ")
        elif char == " ":
            output.append(" ")
        else:
            output.append(char)
    
    phonemes = "".join(output)
    phonemes = re.sub(r"\s+", " ", phonemes).strip()
    return phonemes


# # =========================
# # 6. TEST
# # =========================
# if __name__ == "__main__":
#     examples = [
#         "من 25 ساڵم هەیە.",
#         "لە ساڵی 2024 کار دەکەم.",
#         "کۆمپانیا 3000000 دۆلار دابرد.",
#         "ئەو بەرهەمی 1200000000 ملیارد قیمەت هەیە.",
#         "ق و ە ر ت ی ئ ح ۆ پ ا س د ف گ ه ژ ک ل ز خ ج ڤ ب ن م و و و و ي ڕ ط ێ ء ع ؤ ث آ ش ذ إ غ‌ أ ك ڵ : ض ص چ ظ ى ة>"
#     ]


#     for text in examples:
#         print("Input :", text)
#         print("Output:", phonemize_sorani(text))
#         print("-" * 50)
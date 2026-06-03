"""
Language detection using trigram frequency analysis and script detection.
No external dependencies required — pure Python implementation.
"""

import re


# Trigram profiles for major Latin-script languages
LANGUAGE_PROFILES = {
    "English": {
        "the", "and", "ing", "her", "hat", "his", "tha", "ere", "ate", "ent",
        "ion", "ter", "was", "you", "ith", "ver", "all", "wit", "thi", "fro",
        "als", "ble", "est", "ive", "oul", "pro", "pre", "con",
        "ent", "ati", "igh", "str", "ght", "rig", "ect", "per", "ove",
        "ous", "tio", "nce", "men", "ear", "ome", "hin", "out", "whi", "not",
        "ess", "tat", "ted", "but", "one", "din", "pen", "nder", "ound",
    },
    "Spanish": {
        "que", "ent", "los", "las", "del", "par", "est", "ado", "con",
        "com", "tra", "nte", "res", "mos", "aba", "ante",
        "ien", "ara", "ero", "tos", "ido", "idad", "ura",
        "por", "per", "eri", "cia", "dos", "una", "como",
        "des", "sta", "ero", "men", "cion",
    },
    "French": {
        "les", "ent", "que", "des", "ion", "ait", "ous", "est", "par", "ant",
        "our", "men", "con", "res", "ais", "eur", "une", "sur", "pas",
        "qui", "dan", "com", "tre", "eur", "ment",
        "mais", "avec", "sont", "pour", "dans", "cette", "tout", "plus", "nous",
        "tion", "oir", "eme",
    },
    "German": {
        "ein", "ich", "die", "und", "der", "den", "ung", "sch", "eit", "ber",
        "cht", "gen", "ver", "ine", "des", "ent", "ach", "ers", "ter", "nen",
        "lic", "ste", "ges", "auf", "mit", "eine", "sich", "icht",
        "nicht", "auch", "noch", "aber", "wird", "wenn", "nach",
        "werden", "diese", "kann", "haben", "mehr", "nur", "schon",
    },
    "Italian": {
        "che", "ent", "ion", "con", "per", "ato", "ell", "nte", "tto",
        "gli", "del", "lle", "are", "sta", "com",
        "zione", "mente", "questo", "questa", "sono", "come", "anche",
        "della", "degli", "nella", "stato", "stata", "molto", "ogni",
    },
    "Portuguese": {
        "que", "ent", "ado", "par", "com", "con", "res",
        "dos", "ade", "nte", "mos", "ara", "ero", "ido", "ura",
        "por", "per", "eri", "cia", "tos", "uma", "como",
        "esta", "isso", "mais", "tem", "para", "tambem",
    },
    "Dutch": {
        "een", "van", "het", "den", "ijk", "aar", "ver", "oor", "uit", "bij",
        "gen", "sch", "die", "niet", "ook", "maar", "dan", "wel", "nog", "zou",
        "deze", "veel", "alle", "naar", "haar", "hun", "echter", "omdat", "over",
    },
    "Turkish": {
        "bir", "ve", "bu", "ile", "olan", "den", "dan", "lar", "ler",
        "gibi", "daha", "kadar", "sonra", "ancak", "fakat",
        "ama", "her", "butun", "diger", "olarak",
    },
    "Polish": {
        "nie", "jest", "sie", "ze", "co", "jak", "ale", "za",
        "od", "po", "przez", "przy", "przed", "pod", "nad",
        "ich", "tak", "tylko", "ktore", "ktory", "ktora", "moze", "mozna",
    },
    "Swedish": {
        "och", "att", "det", "som", "med", "den", "har", "inte", "var",
        "ett", "till", "kan", "men", "ska", "alla", "efter",
        "eller", "andra", "bara", "mellan", "innan", "sedan",
    },
    "Indonesian": {
        "dan", "yang", "untuk", "dari", "pada", "dengan", "ini", "itu",
        "ada", "akan", "oleh", "juga", "telah", "dapat", "sudah", "karena",
        "atau", "dalam", "tidak", "mereka", "lebih", "sangat", "adalah",
    },
}

# Script-based detection for non-Latin scripts
SCRIPT_PATTERNS = {
    "Chinese": re.compile(r'[\u4e00-\u9fff]'),
    "Japanese": re.compile(r'[\u3040-\u309f\u30a0-\u30ff]'),
    "Korean": re.compile(r'[\uac00-\ud7af\u1100-\u11ff]'),
    "Arabic": re.compile(r'[\u0600-\u06ff]'),
    "Hindi": re.compile(r'[\u0900-\u097f]'),
    "Thai": re.compile(r'[\u0e00-\u0e7f]'),
    "Russian": re.compile(r'[\u0400-\u04ff]'),
    "Greek": re.compile(r'[\u0370-\u03ff]'),
    "Hebrew": re.compile(r'[\u0590-\u05ff]'),
}


def _extract_trigrams(text: str) -> list[str]:
    """Extract character trigrams from text."""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s]', '', text)
    trigrams = []
    for word in text.split():
        if len(word) >= 3:
            for i in range(len(word) - 2):
                trigrams.append(word[i:i + 3])
    return trigrams


def _detect_by_script(text: str) -> str | None:
    """Detect language by unique script characters."""
    script_counts: dict[str, int] = {}
    for lang, pattern in SCRIPT_PATTERNS.items():
        matches = pattern.findall(text)
        if matches:
            script_counts[lang] = len(matches)
    if script_counts:
        return max(script_counts, key=script_counts.get)
    return None


def detect(text: str) -> dict:
    """
    Detect the language of the given text.

    Returns dict with keys:
        - language: detected language name (str)
        - confidence: score 0.0 to 1.0 (float)
        - method: "script", "trigram", or "none" (str)
    """
    if not text or not text.strip():
        return {"language": "Unknown", "confidence": 0.0, "method": "none"}

    text = text.strip()

    # 1. Script-based detection (most reliable for non-Latin scripts)
    script_lang = _detect_by_script(text)
    if script_lang:
        return {"language": script_lang, "confidence": 0.95, "method": "script"}

    # 2. Trigram frequency analysis
    trigrams = _extract_trigrams(text)
    if not trigrams:
        return {"language": "Unknown", "confidence": 0.0, "method": "none"}

    trigram_set = set(trigrams)
    scores: dict[str, float] = {}

    for lang, profile in LANGUAGE_PROFILES.items():
        if lang in SCRIPT_PATTERNS:
            continue
        overlap = trigram_set & profile
        if overlap:
            scores[lang] = len(overlap) / len(profile)

    if not scores:
        return {"language": "Unknown", "confidence": 0.0, "method": "trigram"}

    best_lang = max(scores, key=scores.get)
    raw_confidence = scores[best_lang]
    total_score = sum(scores.values())
    confidence = (raw_confidence / total_score) if total_score > 0 else 0.0
    confidence = max(0.1, min(0.95, confidence))

    return {
        "language": best_lang,
        "confidence": round(confidence, 2),
        "method": "trigram",
    }


def detect_batch(texts: list[str]) -> list[dict]:
    """Detect language for multiple texts."""
    return [detect(text) for text in texts]

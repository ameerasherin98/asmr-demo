# very simple placeholder normalizer
def normalize_text(text: str) -> str:
    if not text:
        return text
    return text.strip().capitalize()

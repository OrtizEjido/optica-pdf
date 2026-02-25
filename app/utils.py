import re

def safe_filename(text: str) -> str:
    text = (text or "").strip()
    text = re.sub(r'[\\/:*?"<>|]+', "", text)  # inválidos Windows
    text = re.sub(r"\s+", "_", text)
    return text or "SIN_NOMBRE"
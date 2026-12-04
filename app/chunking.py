
def chunk_text(text, chunk_size=300, overlap=50):
    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")

    chunks = []
    start = 0
    step = chunk_size - overlap

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += step

    return chunks


import re

def sentence_chunking(text, chunk_size=300):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    chunks = []
    current_chunk = ""

    for sentence in sentences:
        if not sentence:
            continue

        if len(current_chunk) + len(sentence) + 1 <= chunk_size:
            current_chunk = f"{current_chunk} {sentence}".strip()
        else:
            if current_chunk:
                chunks.append(current_chunk)

            current_chunk = sentence

    if current_chunk:
        chunks.append(current_chunk)

    return chunks

def recursive_chunking(text, chunk_size=300):
    separators = ["\n\n", "\n", ". ", " "]

    chunks = []

    def split_text(text, separators):
        if len(text) <= chunk_size:
            return [text] if text.strip() else []

        if not separators:
            return [
                text[i:i + chunk_size]
                for i in range(0, len(text), chunk_size)
            ]

        separator = separators[0]
        parts = text.split(separator)

        if len(parts) == 1:
            return split_text(text, separators[1:])

        result = []
        current = ""

        for part in parts:
            candidate = current + separator + part if current else part

            if len(candidate) <= chunk_size:
                current = candidate
            else:
                if current:
                    result.extend(split_text(current, separators[1:]))
                current = part

        if current:
            result.extend(split_text(current, separators[1:]))

        return result

    chunks = split_text(text, separators)
    return chunks

"""chunker.py - split text on paragraphs with a size limit and overlap."""
def chunks(text, limit=800, overlap=1):
    paras = [p.strip() for p in text.split("\n\n") if p.strip()]
    out, current = [], []
    for p in paras:
        if current and sum(map(len, current)) + len(p) > limit:
            out.append("\n\n".join(current))
            current = current[-overlap:] if overlap else []
        current.append(p)
    if current:
        out.append("\n\n".join(current))
    return out

if __name__ == "__main__":
    text = "\n\n".join(f"Paragraph {i} " + "word " * 60 for i in range(6))
    print([len(c) for c in chunks(text)])

"""keyword_search.py - a small ranked keyword search."""
import collections, math, re

def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def search(query, docs, top=3):
    tf = {k: collections.Counter(words(v)) for k, v in docs.items()}
    df = collections.Counter(w for c in tf.values() for w in c)
    def score(name):
        return sum(tf[name][w] / (tf[name][w] + 1) * math.log(1 + len(docs) / df[w])
                   for w in words(query) if df[w])
    ranked = sorted(docs, key=score, reverse=True)
    return [(n, round(score(n), 2)) for n in ranked[:top] if score(n) > 0]

if __name__ == "__main__":
    docs = {"a": "Fire door rating FD30 schedule", "b": "Holiday request process"}
    print(search("FD30 door", docs))

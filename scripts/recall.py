"""recall.py - share of questions whose correct document was retrieved."""
def recall(results, expected, k=5):
    hits = sum(expected[q] in results.get(q, [])[:k] for q in expected)
    return hits / len(expected)

if __name__ == "__main__":
    print(recall({"q1": ["a", "b"], "q2": ["c"]}, {"q1": "b", "q2": "d"}))

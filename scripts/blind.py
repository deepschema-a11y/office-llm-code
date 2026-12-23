"""blind.py - shuffle answers so the judge cannot see which model wrote them."""
import random

def blind(answers, seed=7):
    items = list(answers.items())
    random.Random(seed).shuffle(items)
    shown = {f"Answer {chr(65 + i)}": text for i, (_, text) in enumerate(items)}
    key = {f"Answer {chr(65 + i)}": model for i, (model, _) in enumerate(items)}
    return shown, key

if __name__ == "__main__":
    print(blind({"model-x": "Yes.", "model-y": "No."})[0])

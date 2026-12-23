"""ask.py - send one question to a local chat endpoint."""
import json, sys, urllib.request

def build(question, model):
    return {"model": model, "messages": [{"role": "user", "content": question}], "stream": False}

def ask(question, model, url="http://127.0.0.1:11434/v1/chat/completions"):
    req = urllib.request.Request(url, json.dumps(build(question, model)).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.load(resp)["choices"][0]["message"]["content"]

if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(ask(sys.argv[2], sys.argv[1]))
    else:
        print(build("Hello", "your-model"))

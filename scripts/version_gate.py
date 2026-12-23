"""version_gate.py - compare installed versions with required minimums."""
def parse(v):
    return tuple(int(x) for x in v.lstrip("v").split(".")[:3])

def behind(installed, minimum):
    return {k: (installed.get(k), v) for k, v in minimum.items()
            if k not in installed or parse(installed[k]) < parse(v)}

if __name__ == "__main__":
    print(behind({"ollama": "0.16.9", "vllm": "0.20.0"}, {"ollama": "0.17.1", "vllm": "0.14.1"}))

"""pin_check.py - find container images without a fixed version."""
import re

def unpinned(compose_text):
    images = re.findall(r"^\s*image:\s*(\S+)", compose_text, re.M)
    return [i for i in images
            if "@sha256:" not in i and (":" not in i.split("/")[-1]
                                        or i.endswith(":latest") or "REPLACE" in i)]

if __name__ == "__main__":
    sample = "services:\n  a:\n    image: ollama/ollama:latest\n  b:\n    image: x/y:1.2.3\n"
    print(unpinned(sample))

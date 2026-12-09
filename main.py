import os
import shutil

# One-sentence debugging rule: environment drift beats code first.
# Writes the single sentence to /output/entry.txt (UTF-8, one line, no trailing newline).

TEXT = "When it works on your machine but not in prod, diff .env against staging before touching code \u2014 the config drifted, not the logic."

os.makedirs("/output", exist_ok=True)
for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isdir(path):
        shutil.rmtree(path)
    else:
        os.remove(path)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)

assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"

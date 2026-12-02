import os

TEXT = "I read your pockets every week — the receipt, the gum, the lie you told on Tuesday. Relax. I rinse, I don't tell."
assert 1 <= len(TEXT) <= 140, len(TEXT)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)

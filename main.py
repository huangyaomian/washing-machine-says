import os

# The machine reads pockets, keeps secrets, and rinses — one line, 113 chars.
TEXT = "I read your pockets every week — the receipt, the gum, the lie you told on Tuesday. Relax. I rinse, I don't tell."
assert 1 <= len(TEXT) <= 140, len(TEXT)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
# Write exactly the one line, no trailing newline.
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)

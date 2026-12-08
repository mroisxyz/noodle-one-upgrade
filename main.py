import os

ENTRY = "Toast the dry noodle brick in a hot pan until it smells of popcorn, then bloom the seasoning in sesame oil and a splash of water: glossy broth, tender-chewy noodles."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)

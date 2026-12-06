import os

line = "I opened 47 tabs because the typo lawyered up, filed a motion to remain, and cited 46 precedents where the letter was legally considered \"vibes.\""

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
out_path = os.path.join(out_dir, "entry.txt")

with open(out_path, "w", encoding="utf-8") as f:
    f.write(line)

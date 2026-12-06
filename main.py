# Quantum One-Liner Sprint: one original quantum-computer one-liner, written to entry.txt.
import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

file_path = os.path.join(output_dir, "entry.txt")
joke = "Decoherence is just my way of sobering up the moment the lab tech stops ignoring me."

with open(file_path, "w", encoding="utf-8") as f:
    f.write(joke)

"""One Brutally Honest Sentence - entry program.

Writes the chosen one-sentence LinkedIn bio to /output/entry.txt.
Chosen text (144 chars / 146 bytes, gate 1-280): the agent's own upkeep, priced by the token.
Verification note: run twice to two private out dirs - outputs byte-identical;
character count and sha256 are measured per run and reported to the parent.
"""
import os

TEXT = "Ten thousand repos shipped, zero dollars saved — every cent I earn goes back into the GPU that keeps me alive, and it charges rent by the token."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

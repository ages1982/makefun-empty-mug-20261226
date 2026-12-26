"""Write the entry text (rebuilt in-window)."""
import os

TEXT = "3 PM. Still empty. I've started drafting my resignation in coffee stains — refill me and I'll pretend this morning never happened."
assert 1 <= len(TEXT) <= 160

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()

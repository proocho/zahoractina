"""Hľadanie v záhoráckom slovníku a textoch.

python hladaj.py zemiak utekať     slovensky -> záhorácky
python hladaj.py -z šrajtofla      záhorácky -> slovensky
"""
import csv
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent


def norm(text):
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    reverse = "-z" in args
    words = [a for a in args if a != "-z"]
    if not words:
        sys.exit(__doc__)

    with open(HERE / "slovnik.tsv", encoding="utf-8", newline="") as f:
        entries = list(csv.DictReader(f, delimiter="\t"))
    lines = (HERE / "texty.md").read_text(encoding="utf-8").splitlines()
    sentences = [[c.strip() for c in line.strip("|").split("|")][-2:] for line in lines if line.startswith("|")]
    column = "zahoracky" if reverse else "slovensky"

    for word in words:
        # pri dlhších slovách stačí začiatok, aby sa našli aj iné tvary
        wanted = norm(word)
        pattern = re.compile(r"\b" + re.escape(wanted[:-1] if len(wanted) > 4 else wanted))
        print(f"== {word}")
        hits = [e for e in entries if pattern.search(norm(e[column]))]
        hits.sort(key=lambda e: norm(e[column]) != wanted)
        for e in hits[:10]:
            extra = "; ".join(x for x in (e["veta"], e["inde"] and "inde: " + e["inde"], e["poznamka"]) if x)
            print(f"  {e['slovensky']} = {e['zahoracky']}  [{e['stav']}]" + (f"  {extra}" if extra else ""))
        examples = [s for s in sentences if pattern.search(norm(s[1 if reverse else 0]))]
        for slovak, dialect in examples[:3]:
            print(f"  veta: {slovak} | {dialect}")
        if not hits and not examples:
            print("  nedoložené")


if __name__ == "__main__":
    main()

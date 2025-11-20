import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE / "studenti.json"
OUTPUT = HERE / "studenti_with_ids.json"


def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"[^a-z0-9]+", "_", s)
    s = s.strip("_")
    if not s:
        s = "unknown"
    return s


def main():
    data = []
    if not INPUT.exists():
        print(f"Input file not found: {INPUT}")
        return
    with INPUT.open("r", encoding="utf-8") as f:
        data = json.load(f)

    seen = {}
    numeric = 1
    for item in data:
        name = item.get("nome") or item.get("name") or ""
        base = slugify(str(name))
        # ensure uniqueness by appending suffix when necessary
        if base in seen:
            seen[base] += 1
            new_id = f"{base}_{seen[base]}"
        else:
            seen[base] = 0
            new_id = base
        # also add a simple numeric id
        item["id"] = new_id
        item["_id_num"] = numeric
        numeric += 1

    with OUTPUT.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    print(f"Wrote {len(data)} entries to {OUTPUT}")


if __name__ == "__main__":
    main()

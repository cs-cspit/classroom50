"""Rubric-based keyword grader for the Computer Networks assignment."""
import json, os, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUBRIC = json.loads((HERE / "rubric.json").read_text(encoding="utf-8"))
ANSWERS_DIR = Path(os.environ.get("ANSWERS_DIR", "answers"))


def read_answer(q):
    f = ANSWERS_DIR / f"{q}.md"
    return f.read_text(encoding="utf-8", errors="ignore") if f.exists() else ""


def strip_template(text):
    # ignore the instruction/comment lines students receive in the template
    return re.sub(r"<!--.*?-->", " ", text, flags=re.S)


def word_count(text):
    return len(re.findall(r"\w+", text))


def score_part(text, part):
    t = text.lower()
    hits = [p for p in part["patterns"] if re.search(p, t)]
    ok = len(hits) >= part["min_matches"] and word_count(text) >= RUBRIC["min_words"]
    return (part["marks"] if ok else 0), hits


def grade():
    out = {}
    for q, spec in RUBRIC["questions"].items():
        text = strip_template(read_answer(q))
        parts = {}
        for part in spec["parts"]:
            got, hits = score_part(text, part)
            parts[part["id"]] = {"got": got, "max": part["marks"], "hits": len(hits), "need": part["min_matches"]}
        out[q] = parts
    return out


if __name__ == "__main__":
    import sys
    res = grade()
    total = 0
    for q, parts in res.items():
        s = sum(p["got"] for p in parts.values())
        total += s
        print(f"{q.upper()}: {s}/{sum(p['max'] for p in parts.values())}")
        for name, p in parts.items():
            print(f"   {name:22s} {p['got']}/{p['max']}  (matched {p['hits']}, need {p['need']})")
    print(f"TOTAL: {total}/30")
    if "--json" in sys.argv:
        print(json.dumps({"total": total, "detail": res}))

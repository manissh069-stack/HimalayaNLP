import csv, pathlib, re

HERE = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(HERE / "results_nllb_hard.csv", encoding="utf-8-sig")))

# source term -> acceptable forms in the output (a Maithili speaker should extend this)
GLOSSARY = {
    "दशैं": ["दशैं", "दशहरा", "दुर्गापूजा"],
    "तिहार": ["तिहार", "दीपावली"],
    "हिमाल": ["हिमाल", "हिमालय"],
}
HINDI = {"है", "हैं", "हफ्ता", "महंगी", "अच्छी", "लेकिन", "और", "नहीं", "क्या"}

flagged = 0
for i, r in enumerate(rows, 1):
    words = set(re.findall(r"[\u0900-\u097F]+", r["model_output"]))
    problems = []
    hindi = words & HINDI
    if hindi:
        problems.append("Hindi words: " + ", ".join(hindi))
    for term, ok in GLOSSARY.items():
        if term in r["nepali"] and not any(o in r["model_output"] for o in ok):
            problems.append(f"lost term {term}")
    if problems:
        flagged += 1
        print(i, r["nepali"], "->", r["model_output"], "|", "; ".join(problems))
print("flagged", flagged, "of", len(rows))
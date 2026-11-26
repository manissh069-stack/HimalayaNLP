import pathlib, re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

HERE = pathlib.Path(__file__).parent
langs = ["nepali", "maithili", "newari"]
X, y = [], []
for l in langs:
    f = HERE / f"{l}.txt"
    if not f.exists():
        raise SystemExit(f"Missing file: {f}")
    lines = [s.strip() for s in f.read_text(encoding="utf-8").splitlines() if len(s.strip()) > 15]
    print(l, "->", len(lines), "lines")
    X += lines
    y += [l] * len(lines)

Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = make_pipeline(
    TfidfVectorizer(analyzer="char_wb", ngram_range=(1, 4)),
    LogisticRegression(max_iter=1000, class_weight="balanced"),
)
model.fit(Xtr, ytr)
print(classification_report(yte, model.predict(Xte)))

DEV = re.compile(r"[\u0900-\u097F]")
while True:
    s = input("text: ").strip()
    if len(DEV.findall(s)) < 5:
        print("Need Devanagari text (at least a few letters)")
        continue
    p = model.predict_proba([s])[0]
    best = p.argmax()
    print(model.classes_[best], round(p[best], 2))
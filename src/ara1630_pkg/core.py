"""ARA 1630 — Soil Science Notebook: core analysis (standard library only)."""
import json

AGENT = "ara1630"
PORT = 16300
VERB = "samples"
SCORE_UNIT = ""
FIELD_KEYS = ["ph", "organic_pct", "clay_pct"]
CLASS_NAMES = {
    "en": ["rich", "workable", "needs care"],
    "pt": ["rico", "trabalhável", "precisa cuidado"],
    "es": ["rico", "trabajable", "necesita cuidado"],
}
NAMES = {"en": "Soil Science Notebook", "pt": "Caderno de Ciência do Solo", "es": "Cuaderno de Ciencia del Suelo"}


def score_of(v):
    v = list(v) + [1] * (4 - len(v))
    return 85-abs(v[0]-6.5)*18+v[1]*1.5-v[2]*0.2


def class_index(score):
    if score >= 80:
        return 0
    if score >= 65:
        return 1
    return 2


def analyze(doc):
    items_in = (doc or {}).get("items")
    if not items_in:
        raise ValueError("no items")
    items = []
    for raw in items_in:
        name = str(raw.get("name") or "")
        if not name:
            raise ValueError("item without name")
        group = str(raw.get("group") or "general")
        values = []
        for k in FIELD_KEYS:
            try:
                values.append(float(raw[k]))
            except (KeyError, TypeError, ValueError):
                raise ValueError(f"item {name}: missing numeric field {k}")
        if VERB in ("cultures", "growth") and values[-1] == 0:
            raise ValueError(f"item {name}: days must be > 0")
        score = round(score_of(values), 2)
        items.append({"name": name, "group": group, "values": values,
                       "score": score, "class_index": class_index(score)})
    ordered = sorted(items, key=lambda i: i["score"], reverse=True)
    summary = {
        "count": len(items),
        "average": round(sum(i["score"] for i in items) / len(items), 2),
        "top": ordered[0]["name"], "top_score": ordered[0]["score"],
        "lowest": ordered[-1]["name"], "lowest_score": ordered[-1]["score"],
        "total_third": round(sum(i["values"][2] for i in items), 2),
        "groups": len({i["group"] for i in items}),
    }
    return {"items": items, "summary": summary, "input": doc}


DEMO_INPUT = json.loads("""{"items": [{"name": "Garden bed", "group": "loam", "ph": 6.4, "organic_pct": 5.2, "clay_pct": 28}, {"name": "Clay patch", "group": "clay", "ph": 7.8, "organic_pct": 2.1, "clay_pct": 55}, {"name": "Forest floor", "group": "organic", "ph": 5.3, "organic_pct": 8.4, "clay_pct": 18}, {"name": "Sandy corner", "group": "sand", "ph": 6.9, "organic_pct": 1.2, "clay_pct": 8}, {"name": "Compost mix", "group": "compost", "ph": 6.7, "organic_pct": 12, "clay_pct": 22}]}""")


def demo():
    return analyze(DEMO_INPUT)


def demo_text(lang="en"):
    if lang not in NAMES:
        lang = "en"
    res = demo()
    lines = [f"ARA 1630 — {NAMES[lang]} (demo, 2026-12-18)"]
    for it in res["items"]:
        lines.append(f"- {it['name']:<18} {it['score']:9.2f} {SCORE_UNIT:<5} {CLASS_NAMES[lang][it['class_index']]}")
    sm = res["summary"]
    lines.append(f"{sm['count']} entries · average {sm['average']:.2f} · top {sm['top']} · lowest {sm['lowest']}")
    return "\n".join(lines) + "\n"


def chart_svg():
    res = demo()
    mx = max([abs(i["score"]) for i in res["items"]] + [1])
    h = 90 + len(res["items"]) * 56
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{h}" viewBox="0 0 860 {h}">',
           f'<rect width="860" height="{h}" fill="#0a1120"/>',
           '<text x="24" y="42" fill="#ffffff" font-size="24" font-weight="bold" font-family="sans-serif">ARA 1630 — Soil Science Notebook</text>',
           '<text x="560" y="42" fill="#fb923c" font-size="17" font-family="sans-serif">Soil condition index</text>']
    for i, it in enumerate(res["items"]):
        wdt = max(8, abs(it["score"]) / mx * 520)
        y = 70 + i * 56
        color = "#fb923c" if i % 2 == 0 else "#a3e635"
        out.append(f'<text x="24" y="{y+22}" fill="#dbe7ff" font-size="17" font-family="sans-serif">{it["name"]}</text>')
        out.append(f'<rect x="230" y="{y}" width="{wdt:.1f}" height="30" rx="15" fill="{color}"/>')
        out.append(f'<text x="{242+wdt:.0f}" y="{y+22}" fill="#ffffff" font-size="16" font-family="sans-serif">{it["score"]:.2f} {SCORE_UNIT}</text>')
    out.append("</svg>")
    return "".join(out) + "\n"

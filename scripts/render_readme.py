#!/usr/bin/env python3
"""Render README.md from data/questions.json for the ML interview-questions repo.

The README keeps <!-- TABLE_START --> / <!-- TABLE_END --> around the question
table. Only Machine Learning questions whose date_added falls within the 7
calendar days ending on generated_at (inclusive) are displayed. Older questions
stay in data/questions.json.

Usage:  python3 scripts/render_readme.py
"""
import json
import os
import sys
from datetime import datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUESTIONS = os.path.join(ROOT, "data", "questions.json")
README = os.path.join(ROOT, "README.md")
START, END = "<!-- TABLE_START -->", "<!-- TABLE_END -->"

ROLE = "ml"
CTA_TEXT = "Real-Time AI Interview Assistant by Linkjob.ai"
CTA_URL = "https://www.linkjob.ai/?utm_source=github&utm_medium=table&utm_campaign=ml"
GUIDE_UTM = "utm_source=github&utm_medium=blog_link&utm_campaign=ml"
WINDOW_DAYS = 7
MONTHS = {
    m: i
    for i, m in enumerate(
        ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        1,
    )
}


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def parse_generated_at(value):
    return datetime.strptime(value, "%Y-%m-%d").date()


def parse_date_added(date_added, generated):
    """Parse 'Dec 17' using generated_at's year, rolling back if the date is after generated_at."""
    mon, day = date_added.split()
    month = MONTHS[mon]
    candidate = datetime(generated.year, month, int(day)).date()
    if candidate > generated:
        candidate = datetime(generated.year - 1, month, int(day)).date()
    return candidate


def in_display_window(question, generated):
    added = parse_date_added(question["date_added"], generated)
    start = generated - timedelta(days=WINDOW_DAYS - 1)
    return start <= added <= generated


def with_utm(url):
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}{GUIDE_UTM}"


def cta():
    return f"[{CTA_TEXT}]({CTA_URL})"


def render_row(q):
    guide = f"[📖 Guide]({with_utm(q['related_guide'])})" if q.get("related_guide") else "—"
    return "| " + " | ".join([
        f"**{esc(q['company'])}**",
        esc(q["track"]),
        esc(q["round"]),
        esc(q["question"]),
        guide,
        cta(),
        esc(q["date_added"]),
    ]) + " |"


def ml_questions(data):
    return [q for q in data["questions"] if q.get("role") == ROLE]


def displayed_questions(data):
    generated = parse_generated_at(data["generated_at"])
    rows = [q for q in ml_questions(data) if in_display_window(q, generated)]
    return sorted(rows, key=lambda q: parse_date_added(q["date_added"], generated), reverse=True)


def build_block(data):
    generated = parse_generated_at(data["generated_at"])
    rows = displayed_questions(data)
    stored = ml_questions(data)
    latest = max((q["date_added"] for q in rows), key=lambda d: parse_date_added(d, generated), default="")
    year = generated.year
    lines = [
        f"<p align=\"center\"><sub>Last updated: <b>{latest}, {year}</b> · {len(rows)} questions shown "
        f"from the last {WINDOW_DAYS} days · {len(stored)} stored</sub></p>",
        "",
        "| Company | Role / Track | Round | Question | Related Guide | Real-Time AI Help | Date Added |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for q in rows:
        lines.append(render_row(q))
    return "\n".join(lines) + "\n"


def replace_marked(text, start, end, body):
    if text.count(start) != 1 or text.count(end) != 1 or text.find(start) > text.find(end):
        sys.exit(f"README.md must contain exactly one ordered {start} / {end} pair")
    pre, rest = text.split(start, 1)
    _, post = rest.split(end, 1)
    return pre + start + "\n" + body.rstrip("\n") + "\n" + end + post


def validate(data, readme):
    errors = []
    if readme.count(START) != 1 or readme.count(END) != 1 or readme.find(START) > readme.find(END):
        errors.append("TABLE_START / TABLE_END markers are missing or unordered")
        return errors
    block = readme.split(START, 1)[1].split(END, 1)[0]
    rows = displayed_questions(data)
    data_rows = [ln for ln in block.splitlines() if ln.startswith("| **")]
    if len(data_rows) != len(rows):
        errors.append(f"table has {len(data_rows)} rows, expected {len(rows)}")
    if block.count(CTA_TEXT) != len(rows):
        errors.append("CTA text count does not match displayed questions")
    if block.count(CTA_URL) != len(rows):
        errors.append("table CTA URL count does not match displayed questions")
    generated = parse_generated_at(data["generated_at"])
    for q, line in zip(rows, data_rows):
        if render_row(q) not in block:
            errors.append(f"row for {q['id']} drifted from the table renderer")
        if q.get("related_guide") and with_utm(q["related_guide"]) not in line:
            errors.append(f"guide link missing for {q['id']}")
        if not in_display_window(q, generated):
            errors.append(f"{q['id']} is outside the 7-day window")
    hidden = [q for q in ml_questions(data) if not in_display_window(q, generated)]
    for q in hidden:
        if q["question"] in block:
            errors.append(f"older question {q['id']} should not be displayed")
    if "github.com/hilinkjob" in readme:
        errors.append("README must not link to other hilinkjob GitHub repositories")
    if 'src="./static/img/linkjob-cta.svg"' not in readme:
        errors.append("primary CTA image is missing")
    if 'src="./static/img/full-guides-cta.svg"' not in readme:
        errors.append("full-list CTA image is missing")
    if "utm_medium=repo&utm_campaign=ml" not in readme:
        errors.append("primary README CTA was dropped")
    if "utm_medium=full_list&utm_campaign=ml" not in readme:
        errors.append("full-list CTA was dropped")
    return errors


def main():
    data = json.load(open(QUESTIONS, encoding="utf-8"))
    if not data.get("generated_at"):
        sys.exit("questions.json is missing generated_at")
    unknown = sorted({q.get("role") for q in data["questions"]} - {ROLE})
    if unknown:
        sys.exit(f"questions.json has non-ML roles: {unknown}")
    readme = open(README, encoding="utf-8").read()
    readme = replace_marked(readme, START, END, build_block(data))
    with open(README, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(readme)
    rows = displayed_questions(data)
    stored = ml_questions(data)
    print(f"README.md updated: {len(rows)} of {len(stored)} ML questions displayed")
    errors = validate(data, readme)
    for err in errors:
        print("INVALID:", err)
    if errors:
        sys.exit(1)
    print("validated README.md")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write a deck out as a talk script: each slide's words, what to say, and the running time.

    python3 tools/script.py lecture.md ../lecture-script.md
    make scripts

The deck is the source. Minutes come from the first words of each slide's notes ("2 minutes.",
"1.5 minutes."); the sections follow the tag at the top of the slides (the `_header` directive).
"""
import re
import sys
from datetime import date
from pathlib import Path

DIRECTIVE = re.compile(r"^\s*_?(class|paginate|header|footer|backgroundColor|color|style)\s*:", re.M)


def plain(md: str) -> str:
    s = re.sub(r"```.*?```", lambda m: " ".join(m.group(0).split("\n")[1:-1]), md, flags=re.S)
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"<img [^>]*alt=\"([^\"]*)\"[^>]*>", r"[figure: \1]", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"^#+\s*|^\s*[-*]\s+|\*\*|\|", " ", s, flags=re.M)
    s = re.sub(r"^\s*-{3,}\s*$", " ", s, flags=re.M)
    s = s.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    return re.sub(r"\s+", " ", s).strip()


def main(src: Path, out: Path):
    text = src.read_text()
    front, body = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S).groups()
    title = re.search(r'^title:\s*"?(.*?)"?$', front, re.M).group(1)
    slides = re.split(r"\n---\n", body)
    lines = [f"# {title}: the talk, slide by slide", "",
             f"Written from `slides/{src.name}` on {date.today().isoformat()}. The deck is the source: run `make scripts` after changing it.", ""]
    total, section, backup = 0.0, None, False
    for n, s in enumerate(slides, 1):
        comments = re.findall(r"<!--(.*?)-->", s, re.S)
        notes = [c.strip() for c in comments if not DIRECTIVE.search(c)]
        header = re.search(r'_header:\s*"([^"]*)"', s)
        words = plain(re.sub(r"<!--.*?-->", " ", s, flags=re.S))
        head = re.search(r"^#{1,2} (.+)$", s, re.M)
        name = plain(head.group(1)) if head else words[:60]
        say = "\n\n".join(notes)
        m = re.match(r"(\d+(?:\.\d+)?) minutes?\b", say)
        mins = float(m.group(1)) if m else 0
        if name == "Backup slides":                          # backups are for questions: not in the running time
            backup = True
            lines += ["## Backup slides, for questions (not in the running time)", ""]
            continue
        total += 0 if backup else mins
        sec = header.group(1) if header else ("Part divider" if "_class: divider" in s else None)
        if sec and sec != section and not sec.startswith("Part divider") and not backup:
            lines += [f"## {sec}", ""]
            section = sec
        when = f"{mins:g} min" if backup else f"{mins:g} min, {total:g} so far"
        lines += [f"### {n}. {name} ({when})", "", f"**On the slide:** {words}", ""]
        if say:
            paras = say.split("\n\n")
            lines += [f"**Say:** {paras[0]}", ""] + [f"> {p}\n" for p in paras[1:]]
    out.write_text("\n".join(lines).rstrip() + "\n")
    print(f"{out}: {len(slides)} slides, {total:g} minutes of talk in the notes")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))

import argparse, json, re
from pathlib import Path

def blocks(text): return [re.sub(r"\s+"," ",x).strip() for x in re.split(r"\n\s*\n",text) if x.strip()]
def tokens(text): return set(re.findall(r"\w+",text.lower()))
def similarity(a,b):
 left,right=tokens(a),tokens(b); return len(left&right)/len(left|right) if left|right else 1

def markdown_blocks(text):
    """Yield the first source line and normalized text for each ATX section."""
    section = []
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if fence.fullmatch(line):
                fence = None
        elif match := re.match(r" {0,3}(`{3,}(?=[^`]*$)|~{3,})", line):
            marker = match.group(1)
            fence = re.compile(r" {0,3}%s{%d,}[ \t]*" % (marker[0], len(marker)))
        elif section and re.match(r" {0,3}#{1,6}(?:[ \t]|$)", line):
            yield start, " ".join(section)
            section = []
        if line.strip():
            if not section:
                start = number
            section.append(" ".join(line.split()))
    if section:
        yield start, " ".join(section)


def find(text, threshold=.8, *, markdown=False):
    sections = list(markdown_blocks(text)) if markdown else []
    items = [body for _, body in sections] if markdown else blocks(text)
    rows = []
    for i, a in enumerate(items):
        for j, b in enumerate(items[i+1:], i+1):
            score = similarity(a, b)
            if score >= threshold:
                row = {"a": i+1, "b": j+1, "similarity": round(score, 3),
                       "exact": a == b, "preview": a[:100]}
                if markdown:
                    row.update(a_line=sections[i][0], b_line=sections[j][0])
                rows.append(row)
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description="Find exact and near-duplicate text blocks")
    p.add_argument("file")
    p.add_argument("--threshold", type=float, default=.8)
    p.add_argument("--json", action="store_true")
    p.add_argument("--markdown", action="store_true",
                   help="Compare Markdown sections starting at # headings and report source lines")
    a = p.parse_args(argv)
    rows = find(Path(a.file).read_text(), a.threshold, markdown=a.markdown)
    if a.json:
        print(json.dumps(rows, indent=2))
        return
    lines = []
    for row in rows:
        source = f" (lines {row['a_line']} and {row['b_line']})" if a.markdown else ""
        lines.append(f"- Blocks {row['a']} and {row['b']}{source}: "
                     f"**{row['similarity']:.0%}** similar — {row['preview']}")
    print("# Duplicate Text\n\n" + ("\n".join(lines) or "✅ No duplicates found."))


if __name__=="__main__": main()

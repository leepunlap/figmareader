# -*- coding: utf-8 -*-
"""Make DERIVED-UX-MANUAL.md parallel bilingual (中文 original + English translation).

Run AFTER `python3 derived-ux/build.py` (which regenerates the Chinese-only Markdown)
and after all i18n_zh_en/part_*.json dictionaries are assembled.

Output written to BOTH:
  - repo root DERIVED-UX-MANUAL.md
  - analysis/derived-ux-build/derived-ux-manual.md (staged download at /figma/derived-ux-manual.md)

Format guarantees:
- Original Chinese lines and <a id="..."> anchor tags kept verbatim.
- Fenced code blocks untouched.
- Headings: English italic subtitle on next line (no duplicate headings/anchors).
- Bullets / numbered items: nested sub-bullet with English translation (links preserved).
- Blockquotes: ZH blockquote paragraph followed by English paragraph inside same blockquote.
- Tables: same pipe count; each CJK cell becomes `中文<br>English`.
- Ordinary paragraphs: ZH paragraph then blank line then English paragraph.
"""

import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from bilingual_pass import load_dict, CJK  # noqa: E402

TOKEN_RE = re.compile(r"(`[^`]+`|\[[^\]]+\]\([^)]+\)|\*\*)")
LINK_RE = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)$")
MARKER = "<!-- BILINGUAL-MANUAL: parallel Chinese + English (derived-ux/bilingual_md.py) -->"


def translate_inline(s, text_en, missing):
    out = []
    pos = 0
    for m in TOKEN_RE.finditer(s):
        if m.start() > pos:
            piece = s[pos:m.start()]
            out.append(translate_piece(piece, text_en, missing))
        tok = m.group(0)
        if tok.startswith("["):
            lm = LINK_RE.match(tok)
            label, url = lm.group(1), lm.group(2)
            en_label = translate_inline(label, text_en, missing).replace("**", "")
            out.append("[" + en_label + "](" + url + ")")
        else:
            out.append(tok)
        pos = m.end()
    if pos < len(s):
        out.append(translate_piece(s[pos:], text_en, missing))
    joined = "".join(out)
    joined = re.sub(r"\*\*([^*]+?)\s+\*\*", r"**\1**", joined)
    joined = re.sub(r"\*\*\s+([^*]+)\*\*", r"**\1**", joined)
    return joined


FW_MAP = {'，': ', ', '。': '. ', '：': ': ', '；': '; ', '？': '? ', '（': ' (', '）': ') ', '！': '! ', '｜': ' | '}


def clean_fw_text(s):
    for a, b in FW_MAP.items():
        s = s.replace(a, b)
    return re.sub(r' +', ' ', s)


def translate_piece(piece, text_en, missing):
    if not CJK.search(piece):
        return clean_fw_text(piece)
    key = piece.strip()
    if key not in text_en:
        missing.add(key)
        return piece
    lead = piece[: len(piece) - len(piece.lstrip())]
    trail = piece[len(piece.rstrip()):]
    val = text_en[key].strip().replace("\n", " ").replace("|", "/")
    if not trail and val and (val[-1].isascii() and val[-1].isalnum()):
        trail = " "
    return lead + val + trail


def has_cjk_outside_code(s):
    # Remove inline code spans before checking CJK
    no_code = re.sub(r"`[^`]+`", "", s)
    return bool(CJK.search(no_code))


def is_sep_row(line):
    s = line.strip()
    return bool(s) and set(s.replace("|", "").replace(" ", "")) <= set("-:")


def transform(md_text, text_en):
    lines = md_text.splitlines()
    out = []
    missing = set()
    stats = {"headings": 0, "bullets": 0, "numbered": 0, "paragraphs": 0, "blockquotes": 0, "table_cells": 0}

    in_fence = False
    i = 0
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            out.append(raw)
            i += 1
            continue
        if in_fence or not s or s.startswith("<a id=") or is_sep_row(raw) or s == "---":
            out.append(raw)
            i += 1
            continue

        if s.startswith("|"):
            parts = raw.split("|")
            for c in range(1, len(parts) - 1):
                cell = parts[c].strip()
                if has_cjk_outside_code(cell):
                    en_c = translate_inline(cell, text_en, missing).strip().replace("|", "/")
                    parts[c] = " " + cell + "<br>" + en_c + " "
                    stats["table_cells"] += 1
            out.append("|".join(parts))
            i += 1
            continue

        if s.startswith("#"):
            heading_body = re.sub(r"^#+\s*", "", raw.strip())
            en_clean = translate_inline(heading_body, text_en, missing).strip().replace("**", "")
            out.append(raw)
            out.append("*" + en_clean + "*")
            out.append("")
            stats["headings"] += 1
            # consume a single following blank line to avoid double blank spacing
            if i + 1 < len(lines) and lines[i + 1].strip() == "":
                i += 2
            else:
                i += 1
            continue

        bm = re.match(r"^(\s*)([-*])\s+(.*)$", raw)
        nm = re.match(r"^(\s*)(\d+\.)\s+(.*)$", raw)
        if bm or nm:
            m = bm or nm
            indent, marker, body = m.group(1), m.group(2), m.group(3)
            en = translate_inline(body, text_en, missing).strip()
            out.append(raw)
            out.append(indent + "  - " + en)
            stats["numbered" if nm else "bullets"] += 1
            i += 1
            continue

        if s.startswith(">"):
            body = raw.lstrip()[1:].lstrip()
            if has_cjk_outside_code(body):
                en = translate_inline(body, text_en, missing).strip().replace("**", "**")
                out.append(raw)
                out.append(">")
                out.append("> " + en)
                stats["blockquotes"] += 1
            else:
                out.append(raw)
            i += 1
            continue

        # Normal paragraph
        if has_cjk_outside_code(raw):
            en = translate_inline(raw.strip(), text_en, missing).strip()
            out.append(raw)
            out.append("")
            out.append(en)
            out.append("")
            stats["paragraphs"] += 1
            if i + 1 < len(lines) and lines[i + 1].strip() == "":
                i += 2
            else:
                i += 1
            continue

        out.append(raw)
        i += 1

    return out, missing, stats


def validate_md(src_md, out_md):
    errors = []
    def fenced_blocks(md):
        blocks = []
        cur = []
        inside = False
        for l in md.splitlines():
            if l.strip().startswith("```"):
                if inside:
                    blocks.append("\n".join(cur))
                    cur = []
                    inside = False
                else:
                    inside = True
                continue
            if inside:
                cur.append(l)
        return blocks

    if fenced_blocks(src_md) != fenced_blocks(out_md):
        errors.append("Fenced code blocks changed!")

    a_ids = set(re.findall(r'<a id="([^"]+)"></a>', src_md))
    b_ids = set(re.findall(r'<a id="([^"]+)"></a>', out_md))
    if a_ids != b_ids:
        errors.append(f"<a id> anchors changed: missing {sorted(a_ids - b_ids)[:5]} added {sorted(b_ids - a_ids)[:5]}")

    # Internal #fragment links all resolve to explicit anchors or GitHub auto-heading slugs (check explicit anchors referenced)
    for target in set(re.findall(r"\]\(#([^)]+)\)", src_md)):
        if target not in a_ids and target not in out_md:
            errors.append(f"Internal anchor target missing: {target}")

    # Table row pipe counts match original table row pipe counts pairwise for original ZH lines (original lines all present verbatim)
    out_lines = set(out_md.splitlines())
    src_rows = [l for l in src_md.splitlines() if l.strip().startswith("|")]
    # Original ZH-only rows that were unchanged vs modified — check every output table row pipe count equals a source table row pipe count
    src_pipe_counts = {l.count("|") for l in src_rows}
    bad_pipes = [l[:60] for l in out_md.splitlines() if l.strip().startswith("|") and l.count("|") not in src_pipe_counts]
    if bad_pipes:
        errors.append(f"{len(bad_pipes)} output table rows have mismatched pipe counts: {bad_pipes[:3]}")

    # Every EN-only mirror line (non-heading italic subtitle, '  - ' sub-bullets under translated bullets, EN paragraphs) has no CJK outside backticks and 「」
    # Check all lines in output that are not in source set: only nested bullets or paragraphs or italic subtitles (table rows in src not in out_lines check separately)
    added_non_table = [l for l in out_md.splitlines() if l not in out_lines and False]
    in_fence = False
    checked_added = 0
    src_set = set(src_md.splitlines())
    for l in out_md.splitlines():
        s = l.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not s or l in src_set or s == ">":
            continue
        # Skip lines that are original ZH lines with mirrors? s in src_set already handled. Remaining lines are EN mirrors OR blockquote lines? Blockquote EN lines start '> ' and weren't in src_set
        # But ZH lines that contain table pipes changed have s not in src_set — skip table rows here
        if s.startswith("|") or s.startswith("<a id=") or s.startswith("#") or s == "---":
            continue
        if l.startswith(">") and CJK.search(re.sub(r"`[^`]+`|[「『][^」』]*[」』]", "", l)):
            # Original blockquote lines are in src_set; so any CJK here is unexpected
            errors.append("Blockquote line with unexpected CJK outside src_set: " + s[:80])
            break
        no_code = re.sub(r"`[^`]+`|[「『][^」』]*[」』]", "", l)
        if CJK.search(no_code):
            # Could be nested bullet where label contains link to Chinese Figma name? Links labels translated — flag and inspect
            errors.append("Added EN line contains CJK outside code/quotes: " + s[:120])
            if sum(1 for _ in errors) > 8:
                break
        checked_added += 1

    if errors:
        print("MD VALIDATION FAILED:")
        for e in errors[:15]:
            print("  -", e)
        raise SystemExit(1)
    print(f"MD validation PASSED: anchors unchanged ({len(a_ids)}), fenced code blocks identical, table pipe counts consistent, added EN lines CJK-clean ({checked_added} checked).")


def main():
    md_path = ROOT / "DERIVED-UX-MANUAL.md"
    src_md = md_path.read_text(encoding="utf-8")
    if MARKER in src_md:
        raise SystemExit("Refusing to re-apply on already bilingual DERIVED-UX-MANUAL.md — run build.py first for fresh Chinese source.")
    text_en = load_dict()
    out_lines, missing, stats = transform(src_md, text_en)
    if missing:
        print(f"MD PRE-FLIGHT FAILED: {len(missing)} segments lack translations; sample: {sorted(missing)[:12]}")
        for s in sorted(missing)[:20]:
            print("  MISSING:", repr(s))
        raise SystemExit(1)

    intro_note = (
        MARKER + "\n\n"
        "> **閱讀格式 Format**：本手冊為中英對照版——中文原文之後緊接英文翻譯（標題下方斜體、列表下層子項、表格 `<br>` 第二行或段落下方英文段）。\n>\n"
        "> **Reading format**: This manual is parallel bilingual — each Chinese passage is followed immediately by its English translation (italic subtitle under headings, nested sub-bullets, `<br>` line inside table cells, or paragraph below).\n"
    )
    final_md = intro_note + "\n".join(out_lines) + "\n"
    validate_md(src_md, "\n".join(out_lines) + "\n")

    (ROOT / "DERIVED-UX-MANUAL.md").write_text(final_md, encoding="utf-8")
    stg = HERE.parent / "analysis/derived-ux-build/derived-ux-manual.md"
    stg.write_text(final_md, encoding="utf-8")
    print(f"Wrote bilingual Markdown manual: {len(final_md):,} chars (was {len(src_md):,}); stats={stats}")


if __name__ == "__main__":
    main()

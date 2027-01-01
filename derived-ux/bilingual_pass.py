# -*- coding: utf-8 -*-
"""Whole-site bilingual pass (中文 + English) applied to final staged wrapper pages.

Runs AFTER build.py, build_video_scripts.py and build_grouping.py.

Mechanism: for every qualifying leaf text block we wrap its original inline content in
<span class="lang-zh-only">...</span> and append a DOM-mirror English block
<span class="bi-en lang-en-only" lang="en">...</span> (or inline variant bi-en-in for
compact chip/button/summary labels). The English mirror clones the original DOM nodes
(attributes, classes, hrefs, pills, <code> tokens, <strong> structure all preserved) and
only replaces non-<code> text nodes via a complete zh->en dictionary.

Existing CSS already handles visibility:
  html[data-lang="zh"] .lang-en-only  -> display:none
  html[data-lang="en"] .lang-zh-only  -> display:none
So zh / en / both all work with zero additional layout shift beyond intentional filtering.
"""

import copy
import json
import pathlib
import re
import sys

import lxml.html

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
STAGE = ROOT / "analysis/derived-ux-build"
DICT_DIR = HERE / "i18n_zh_en"
DICT_JSON = HERE / "i18n_zh_en_full.json"
BATCH_DIR = pathlib.Path("/tmp/bi_batches")

sys.path.insert(0, str(HERE))
import ui_kit  # noqa: E402
from screen_en import SCREEN_EN  # noqa: E402
from grouping_data import DOMAIN_GROUPS  # noqa: E402

CJK = re.compile(r"[\u4e00-\u9fff]")
BLOCK_CHILD_TAGS = {
    "p", "ul", "ol", "table", "div", "section", "figure", "details",
    "header", "nav", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote",
}
TARGET_TAGS = {
    "p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th", "summary",
    "figcaption", "blockquote", "button", "div", "span", "label", "a", "footer",
}
SKIP_ANCESTOR_TAGS = {"script", "style", "code", "pre", "svg", "title"}
SKIP_ANCESTOR_CLASSES = {
    "gnav", "gn-langbar", "ut-pop", "sp-pop", "sp", "sm-title",
    "lang-zh-only", "lang-en-only", "bi-en", "bi-en-in",
}
SKIP_SELF_CLASSES = {
    "sm-title", "dtile-en", "gn-en", "gn-zh-lbl", "name", "gal-act-btn",
    "lang-zh-only", "lang-en-only", "bi-en", "bi-en-in", "name-en",
    "vs-visual-en", "vs-en-sub", "vs-en-p", "vs-vo-en", "vs-dlg-en",
    "vs-cap-en", "grp-brief-en", "d-en-sub", "sm-en", "sp-en-b", "leg-en",
    # Already paired ZH classes that are hidden in EN via CSS or paired with explicit EN:
    "vs-visual", "vs-cap-zh", "grp-brief-peek",
}


def cls_set(el):
    return set((el.get("class") or "").split())


def tag_name(el):
    return el.tag.lower() if isinstance(el.tag, str) else ""


def walk_texts(node):
    tag = tag_name(node)
    if tag not in ("code", "script", "style") and node.text:
        yield node.text
    for ch in node:
        yield from walk_texts(ch)
        if ch.tail:
            yield ch.tail


def iter_translatable_slots(el):
    """Yield (owner_element_or_parent, kind, index_or_none, original_string) slots for text replacement."""
    tag = tag_name(el)
    if tag not in ("code", "script", "style") and el.text and CJK.search(el.text):
        yield ("text", el, None, el.text)
    for i, ch in enumerate(el):
        for item in iter_translatable_slots(ch):
            yield item
        if ch.tail and CJK.search(ch.tail):
            yield ("tail", ch, None, ch.tail)


def has_paired_marker(el):
    for d in el.iterdescendants():
        cs = cls_set(d)
        if "lang-zh-only" in cs or "lang-en-only" in cs:
            return True
    return False


def find_blocks(doc):
    covered = set()
    out = []
    for el in doc.iter():
        tag = tag_name(el)
        if tag not in TARGET_TAGS:
            continue
        if el in covered:
            continue
        cs = cls_set(el)
        if cs & SKIP_SELF_CLASSES:
            continue
        # ancestor checks
        skip = False
        p = el.getparent()
        while p is not None:
            pt = tag_name(p)
            if pt in SKIP_ANCESTOR_TAGS or (cls_set(p) & SKIP_ANCESTOR_CLASSES):
                skip = True
                break
            p = p.getparent()
        if skip:
            continue
        if tag == "h1":
            pa = el.getparent()
            in_detail_meta = False
            while pa is not None:
                if "detail__meta" in cls_set(pa):
                    in_detail_meta = True
                    break
                pa = pa.getparent()
            if in_detail_meta:
                continue
        if has_paired_marker(el):
            continue
        # leaf check: no block-level element descendants
        has_blk = False
        for d in el.iterdescendants():
            if tag_name(d) in BLOCK_CHILD_TAGS:
                has_blk = True
                break
        if has_blk:
            continue
        # must contain at least one CJK char outside <code>
        texts = list(walk_texts(el))
        cjk_count = sum(len(CJK.findall(t)) for t in texts)
        if cjk_count < 1:
            continue
        out.append(el)
        for d in el.iter():
            covered.add(d)
    return out


def use_inline_span(el):
    tag = tag_name(el)
    cs = cls_set(el)
    if tag in ("span", "button", "summary", "label", "a"):
        return True
    if cs & {"links", "chip-row", "d-pills", "btn-row", "tags"}:
        return True
    # short tag-like labels with no <br> and no links
    if tag == "div" and len("".join(walk_texts(el))) <= 12 and not el.xpath(".//br|.//a"):
        return True
    return False


def parse_inner(html_fragment):
    wrapper = lxml.html.fromstring("<div>" + html_fragment + "</div>")
    return wrapper


def brief_plain_key(brief):
    s = re.sub(r"<[^>]+>", "", brief)
    s = s.replace("`", "")
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def collect_all_strings():
    strings = set()
    files = sorted(STAGE.glob("*.html")) + sorted((STAGE / "detail").glob("*.html"))
    assert len(files) == 261, f"Expected 261 staged wrapper pages, got {len(files)}"
    per_file = {}
    for f in files:
        raw = f.read_text(encoding="utf-8")
        doc = lxml.html.fromstring(raw.encode("utf-8"))
        blocks = find_blocks(doc)
        per_file[str(f.relative_to(STAGE))] = len(blocks)
        for b in blocks:
            for t in walk_texts(b):
                if CJK.search(t) and t.strip():
                    strings.add(t.strip())
    # Full plain-text briefs for the 17 domain groups (used to upgrade .grp-brief-en to full EN brief)
    brief_plain = []
    for g in DOMAIN_GROUPS:
        s = brief_plain_key(g["brief"])
        strings.add(s)
        brief_plain.append(s)
    return strings, per_file, brief_plain


def extract_batches(n_batches=11):
    strings, per_file, brief_plain = collect_all_strings()
    # Sort by descending length then alphabetically so long prose is spread evenly across batches
    ordered = sorted(strings, key=lambda s: (-len(s) % 97, -len(s), s))
    # Round-robin assignment after length sort distributes long/short evenly
    buckets = [[] for _ in range(n_batches)]
    for i, s in enumerate(ordered):
        buckets[i % n_batches].append(s)
    BATCH_DIR.mkdir(parents=True, exist_ok=True)
    manifest = []
    for i, b in enumerate(buckets, 1):
        b_sorted = sorted(b)
        p = BATCH_DIR / f"batch_{i:02d}.json"
        p.write_text(json.dumps(b_sorted, ensure_ascii=False, indent=1), encoding="utf-8")
        manifest.append({"part": i, "file": str(p), "out": str(DICT_DIR / f"part_{i:02d}.json"), "count": len(b)})
    (BATCH_DIR / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Extracted {len(strings)} unique strings across {n_batches} batches; total CJK={sum(len(CJK.findall(s)) for s in strings)}")
    print("Block counts per page (min/median/max):", min(per_file.values()), sorted(per_file.values())[len(per_file)//2], max(per_file.values()))
    return manifest


def load_dict():
    data = {}
    files = sorted(DICT_DIR.glob("part_*.json"))
    main_files = [p for p in files if p.name != "part_12_nav.json"]
    nav_files = [p for p in files if p.name == "part_12_nav.json"]
    for p in main_files:
        obj = json.loads(p.read_text(encoding="utf-8"))
        for k, v in obj.items():
            if k in data and data[k] != v:
                raise ValueError(f"Conflicting duplicate main-batch key: {k[:60]}")
            data[k] = v
    for p in nav_files:
        obj = json.loads(p.read_text(encoding="utf-8"))
        for k, v in obj.items():
            data.setdefault(k, v)
    return data


def find_nav_blocks(doc):
    out = []
    covered = set()
    for panel in doc.xpath('//*[contains(concat(" ", normalize-space(@class), " "), " gn-menu ") or contains(concat(" ", normalize-space(@class), " "), " gn-float-card ")]'):
        for el in panel.iter():
            tag = tag_name(el)
            if tag not in ("span", "b", "strong", "li", "div", "a"):
                continue
            if el in covered or len(el) != 0:
                continue
            cs = cls_set(el)
            if cs & {"leg-en", "gn-en", "gn-zh-lbl", "sp-lead"}:
                continue
            p = el.getparent()
            skip = False
            while p is not None and p is not panel.getparent():
                if cls_set(p) & {"sp", "ut", "sp-pop", "ut-pop", "gn-btn", "lang-zh-only", "lang-en-only", "bi-en", "bi-en-in"}:
                    skip = True
                    break
                p = p.getparent()
            if skip:
                continue
            # Skip Chinese legend span already followed by .leg-en English span
            nxt = el.getnext()
            if nxt is not None and ("leg-en" in cls_set(nxt) or "gn-en" in cls_set(nxt)):
                continue
            t = (el.text or "").strip()
            if not t or not CJK.search(t):
                continue
            out.append(el)
            covered.add(el)
    return out


def wrap_one(el, text_en):
    orig_children = list(el)
    orig_text = el.text

    clone = copy.deepcopy(el)
    for sub in clone.iter():
        if "id" in sub.attrib:
            del sub.attrib["id"]

    def repl_one(orig):
        key = orig.strip()
        if key not in text_en:
            raise KeyError("Missing translation for text node: " + key[:120])
        lead = orig[: len(orig) - len(orig.lstrip())]
        trail = orig[len(orig.rstrip()):]
        val = text_en[key].strip()
        # Prevent glued words across inline element boundaries when English needs spaces
        if not trail and val and (val[-1].isascii() and val[-1].isalnum()):
            trail = " "
        return lead + val + trail

    def apply_slots(node):
        tag = tag_name(node)
        if tag not in ("code", "script", "style") and node.text and CJK.search(node.text):
            node.text = repl_one(node.text)
        for ch in node:
            apply_slots(ch)
            if ch.tail and CJK.search(ch.tail):
                ch.tail = repl_one(ch.tail)

    apply_slots(clone)
    en_children = list(clone)
    for ch in en_children:
        clone.remove(ch)
    en_text = clone.text

    for ch in orig_children:
        el.remove(ch)
    el.text = None
    zh_span = lxml.html.Element("span")
    zh_span.set("class", "lang-zh-only")
    zh_span.text = orig_text
    for ch in orig_children:
        zh_span.append(ch)
    el.append(zh_span)

    inline = use_inline_span(el) or (tag_name(el) in ("span", "b", "strong") and len("".join(walk_texts(el))) <= 16)
    en_cls = "bi-en-in lang-en-only" if inline else "bi-en lang-en-only"
    en_span = lxml.html.Element("span")
    en_span.set("class", en_cls)
    en_span.set("lang", "en")
    if inline:
        sep = lxml.html.Element("span")
        sep.set("class", "bi-sep")
        sep.text = " · "
        en_span.append(sep)
        if en_text:
            sep.tail = en_text
    else:
        en_span.text = en_text
    for ch in en_children:
        en_span.append(ch)
    el.append(en_span)


SKIP_RESIDUAL_CLASSES = {
    "lang-zh-only", "lang-en-only", "bi-en", "bi-en-in",
    "gnav", "gn-langbar", "sm-title", "name",
}


def iter_residual_slots(el):
    """Yield ('text', owner_el, ref_child_or_None, text) or ('tail', anchor_child, None, text)."""
    tag = tag_name(el)
    if tag in ("code", "script", "style", "title", "svg") or tag == "h1":
        return
    if cls_set(el) & SKIP_RESIDUAL_CLASSES:
        return
    if el.text and CJK.search(el.text):
        ref = el[0] if len(el) else None
        yield ("text", el, ref, el.text)
    for ch in el:
        yield from iter_residual_slots(ch)
        if ch.tail and CJK.search(ch.tail):
            yield ("tail", ch, None, ch.tail)


def apply_residual(doc, text_en, dry_run_collect=False):
    slots = list(iter_residual_slots(doc))
    if dry_run_collect:
        out = set()
        for _, _, _, s in slots:
            if s.strip():
                out.add(s.strip())
        return out
    for kind, anchor, ref, s in slots:
        key = s.strip()
        val = text_en[key].strip()
        lead = s[: len(s) - len(s.lstrip())]
        trail = s[len(s.rstrip()):]
        if not trail and val and (val[-1].isascii() and val[-1].isalnum()):
            trail = " "
        en_txt = lead + val + trail

        zh_span = lxml.html.Element("span")
        zh_span.set("class", "lang-zh-only")
        zh_span.text = s

        en_span = lxml.html.Element("span")
        inline = len(val) <= 80
        en_span.set("class", "bi-en-in lang-en-only" if inline else "bi-en lang-en-only")
        en_span.set("lang", "en")
        en_span.text = en_txt

        if kind == "text":
            owner = anchor
            owner.text = None
            pos = owner.index(ref) if ref is not None and ref in owner else len(owner)
            owner.insert(pos, zh_span)
            owner.insert(pos + 1, en_span)
        else:
            ch = anchor
            parent = ch.getparent()
            ch.tail = None
            pos = parent.index(ch)
            parent.insert(pos + 1, zh_span)
            parent.insert(pos + 2, en_span)
    return len(slots)


def apply_pass():
    text_en = load_dict()
    files = sorted(STAGE.glob("*.html")) + sorted((STAGE / "detail").glob("*.html"))
    assert len(files) == 261
    total_wrapped = 0
    total_nav_wrapped = 0
    total_res_wrapped = 0
    # Pre-flight: dictionary must cover every key selected by current staged HTML
    cur_keys, _, _ = collect_all_strings()
    missing = cur_keys - set(text_en.keys())
    if missing:
        print(f"PRE-FLIGHT FAILED: {len(missing)} strings in staged HTML have no translation; sample: {sorted(missing)[:10]}")
        raise SystemExit(1)

    for f in files:
        raw = f.read_text(encoding="utf-8")
        doctype = "<!DOCTYPE html>" if raw.lstrip().lower().startswith("<!doctype") else None
        doc = lxml.html.fromstring(raw.encode("utf-8"))

        # 0. Upgrade group English brief lines and tooltip English summary to FULL faithful EN brief
        brief_map = {brief_plain_key(g["brief"]): text_en.get(brief_plain_key(g["brief"])) for g in DOMAIN_GROUPS}
        for sec in doc.xpath('//*[contains(concat(" ", normalize-space(@class), " "), " grp-sec-head ")]'):
            peeks = sec.xpath('.//*[contains(concat(" ", normalize-space(@class), " "), " grp-brief-peek ")]')
            if not peeks:
                continue
            plain = re.sub(r"\s+", " ", "".join(peeks[0].itertext())).strip()
            full_en = brief_map.get(plain)
            if full_en:
                for en_el in sec.xpath('.//*[contains(concat(" ", normalize-space(@class), " "), " grp-brief-en ")]'):
                    en_el.text = full_en
                    en_el.set("title", full_en)
                for tip_en in sec.xpath('.//*[contains(concat(" ", normalize-space(@class), " "), " ut-pop ")]//*[contains(concat(" ", normalize-space(@class), " "), " lang-en-only ")]'):
                    tip_en.text = "Full brief (EN): " + full_en

        # 1. Generic outermost leaf block wrapping
        blocks = find_blocks(doc)
        for el in blocks:
            wrap_one(el, text_en)
            total_wrapped += 1

        # 1b. Nav dropdown panels (gn-menu / gn-float-card) leaf strings
        for el in find_nav_blocks(doc):
            wrap_one(el, text_en)
            total_nav_wrapped += 1

        # 1c. Residual text nodes (orphan text inside td/div flex containers, tooltips, jumpbars, badges)
        total_res_wrapped += apply_residual(doc, text_en)

        # 2. Gallery figure cards: add English screen subtitle below Figma verbatim name (without touching p.name text)
        for fig in doc.xpath('//figure[contains(concat(" ", normalize-space(@class), " "), " card ")]'):
            ifr = fig.xpath('.//iframe[@src]')
            if not ifr:
                continue
            src = ifr[0].get("src", "")
            slug = src[:-5] if src.endswith(".html") else src
            en_name = SCREEN_EN.get(slug)
            if not en_name:
                continue
            names = fig.xpath('.//p[contains(concat(" ", normalize-space(@class), " "), " name ")]')
            if not names:
                continue
            p_name = names[0]
            # avoid duplicates if re-run
            nxt = p_name.getnext()
            if nxt is not None and "name-en" in cls_set(nxt):
                continue
            p_en = lxml.html.Element("p")
            p_en.set("class", "name-en lang-en-only")
            p_en.set("lang", "en")
            p_en.text = en_name
            parent = p_name.getparent()
            pos = list(parent).index(p_name)
            parent.insert(pos + 1, p_en)

        # 4. Tidy accidental word doublings inside generated English mirrors only
        for en_el in doc.xpath('//*[contains(concat(" ", normalize-space(@class), " "), " bi-en ") or contains(concat(" ", normalize-space(@class), " "), " bi-en-in ")]'):
            for sub in en_el.iter():
                if sub.text and ("Next Next" in sub.text or "Prev Prev" in sub.text):
                    sub.text = sub.text.replace("Next Next", "Next").replace("Prev Prev", "Prev")
                if sub.tail and ("Next Next" in sub.tail or "Prev Prev" in sub.tail):
                    sub.tail = sub.tail.replace("Next Next", "Next").replace("Prev Prev", "Prev")

        out = lxml.html.tostring(doc, encoding="unicode", method="html", doctype=doctype)
        f.write_text(out, encoding="utf-8")
    print(f"Bilingual pass applied to {len(files)} pages ({total_wrapped} main + {total_nav_wrapped} nav panel + {total_res_wrapped} residual text nodes wrapped).")
    validate_after(text_en)


def validate_after(text_en):
    import posixpath
    files = sorted(STAGE.glob("*.html")) + sorted((STAGE / "detail").glob("*.html"))
    errors = []
    known_html = {str(f.relative_to(STAGE)) for f in files}

    for f in files:
        rel = str(f.relative_to(STAGE))
        txt = f.read_text(encoding="utf-8")
        if not ui_kit.check_only_lang_scripts(txt):
            errors.append(f"Unexpected script tag in {rel}")
        doc = lxml.html.fromstring(txt.encode("utf-8"))
        ids = [e.get("id") for e in doc.xpath("//*[@id]")]
        if len(ids) != len(set(ids)):
            dups = sorted({x for x in ids if ids.count(x) > 1})[:5]
            errors.append(f"Duplicate IDs in {rel}: {dups}")
        # Every .bi-en must have non-empty English text without CJK outside 「」 quotes
        for en in doc.xpath('//*[contains(concat(" ", normalize-space(@class), " "), " bi-en ") or contains(concat(" ", normalize-space(@class), " "), " bi-en-in ")]'):
            body = "".join(en.xpath('.//text()[not(ancestor::code)]')).strip() or (en.text or "").strip()
            stripped_quotes = re.sub(r"[「『][^」』]*[」』]", "", body)
            if not body or len(CJK.findall(stripped_quotes)) > 0:
                errors.append(f"Empty or untranslated Chinese in bi-en on {rel}: {body[:80]}")
                break
        # Residual unwrapped CJK leaf blocks outside whitelisted areas
        rem = find_blocks(doc)
        if rem:
            sample = [("".join(r.itertext()).strip())[:60] for r in rem[:3]]
            errors.append(f"{len(rem)} unwrapped CJK blocks still remain in {rel}: {sample}")

    # Anchor / href integrity: every local #fragment still resolves on its own page
    docs_by_rel = {}
    for f in files:
        rel = str(f.relative_to(STAGE))
        docs_by_rel[rel] = lxml.html.fromstring(f.read_bytes())
    for f in files:
        rel = str(f.relative_to(STAGE))
        doc = docs_by_rel[rel]
        for a in doc.xpath("//a[@href]"):
            h = a.get("href")
            if h.startswith("#") and len(h) > 1:
                if not doc.xpath('//*[@id=$i]', i=h[1:]):
                    errors.append(f"Broken self anchor {h} on {rel}")
                    break
            elif h.endswith(".html") or ".html#" in h:
                path_part, _, frag = h.partition("#")
                base_dir = posixpath.dirname(rel)
                target_rel = posixpath.normpath(posixpath.join(base_dir, path_part))
                if path_part and target_rel not in known_html and "/" not in target_rel.replace("detail/", ""):
                    # root-level raw phone page (e.g. v1-home.html) — allowed
                    pass
                if target_rel in docs_by_rel and frag and not docs_by_rel[target_rel].xpath('//*[@id=$i]', i=frag):
                    errors.append(f"Broken cross-page fragment {h} on {rel}")
                    break

    # Strict final check: zero untranslated Chinese text nodes outside explicitly allowed verbatim/skipped zones
    for f in files:
        rel = str(f.relative_to(STAGE))
        d = docs_by_rel[rel]
        leftover = [s.strip() for _, _, _, s in iter_residual_slots(d) if CJK.search(s)]
        if leftover:
            errors.append(f"{len(leftover)} residual Chinese text nodes left on {rel}: {leftover[:4]}")

    if errors:
        print(f"BILINGUAL VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:30]:
            print("  -", e)
        raise SystemExit(1)
    print(f"BILINGUAL VALIDATION PASSED across {len(files)} pages: 0 missing translations, 0 untranslated blocks left, 0 duplicate IDs, all self/cross anchors intact, only local lang-switch.js.")


if __name__ == "__main__":
    if "--extract" in sys.argv:
        extract_batches(11)
    elif "--apply" in sys.argv:
        apply_pass()

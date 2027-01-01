# -*- coding: utf-8 -*-
"""Quality audit over assembled i18n_zh_en/part_*.json dictionaries."""
import json
import pathlib
import re
import sys

CJK = re.compile(r"[\u4e00-\u9fff]")
PART_DIR = pathlib.Path("derived-ux/i18n_zh_en")


def audit_parts(parts):
    flagged = []
    total = 0
    for p in parts:
        d = json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
        total += len(d)
        for k, v in d.items():
            ks = k.strip()
            vs = v.strip()
            outside = re.sub(r"[「『][^」』]*[」』]", "", vs)
            if CJK.search(outside):
                flagged.append((p, "CJK outside quotes", ks[:70], vs[:90]))
                continue
            kcjk = len(CJK.findall(ks))
            # Long prose check: Chinese char count vs English word count
            en_words = len(re.findall(r"[A-Za-z0-9]+", outside))
            if kcjk >= 30 and en_words < kcjk * 0.35:
                flagged.append((p, f"suspiciously short (cjk={kcjk}, words={en_words})", ks[:90], vs[:110]))
            # Number preservation for prominent multi-digit numbers (ignore single digits like 1/2/3 in prose phrasing)
            k_nums = set(re.findall(r"\d{2,}(?:\.\d+)?", ks))
            v_nums = set(re.findall(r"\d{2,}(?:\.\d+)?", vs))
            missing_nums = k_nums - v_nums
            if missing_nums and len(missing_nums) <= 6:
                flagged.append((p, f"missing numbers {sorted(missing_nums)}", ks[:90], vs[:110]))
    return total, flagged


if __name__ == "__main__":
    paths = sys.argv[1:] or sorted(str(p) for p in PART_DIR.glob("part_*.json"))
    total, flagged = audit_parts(paths)
    print(f"Audited {len(paths)} part files, {total} entries; flagged {len(flagged)} potential issues.")
    by_kind = {}
    for f in flagged:
        by_kind.setdefault(f[1].split(" (")[0][:24], []).append(f)
    for kind, items in sorted(by_kind.items(), key=lambda kv: -len(kv[1])):
        print(f"  [{kind}] {len(items)} items; sample:")
        for item in items[:4]:
            print("     ", item[2], "  ==>  ", item[3])
    out = pathlib.Path("/tmp/bi_audit_flagged.json")
    out.write_text(json.dumps(flagged, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Saved flagged list to", out)

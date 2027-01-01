# -*- coding: utf-8 -*-
"""Assemble MD extra segment batch k (1..3) -> derived-ux/i18n_zh_en/part_3k_md_extra.json."""
import glob
import json
import pathlib
import re
import sys

CJK = re.compile(r"[\u4e00-\u9fff]")


def main():
    k = int(sys.argv[1])
    batch = json.loads(pathlib.Path(f"/tmp/md_extra_batch_{k}.json").read_text(encoding="utf-8"))
    cfiles = sorted(glob.glob(f"/tmp/md_ex{k}_c*.json"), key=lambda p: int(re.search(r"_c(\d+)\.json$", p).group(1)))
    vals = []
    for cf in cfiles:
        arr = json.loads(pathlib.Path(cf).read_text(encoding="utf-8"))
        vals.extend(arr)
    errors = []
    if len(vals) != len(batch):
        errors.append(f"Count mismatch: expected {len(batch)} got {len(vals)}")
    else:
        bad = []
        for i, (kk, v) in enumerate(zip(batch, vals)):
            if not isinstance(v, str) or not v.strip():
                bad.append((i, "empty/non-string", v))
                continue
            outside = re.sub(r"[「『][^」』]*[」』]", "", v)
            if CJK.search(outside):
                bad.append((i, "CJK outside 「」", outside[:90]))
        if bad:
            errors.append(f"{len(bad)} invalid values; first 12: {bad[:12]}")
    if errors:
        print(f"ASSEMBLY FAILED md extra {k}:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)
    out = pathlib.Path(f"derived-ux/i18n_zh_en/part_3{k}_md_extra.json")
    out.write_text(json.dumps(dict(zip(batch, vals)), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK md extra {k}: {len(vals)} written to {out}")


if __name__ == "__main__":
    main()

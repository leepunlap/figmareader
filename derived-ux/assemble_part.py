# -*- coding: utf-8 -*-
"""Assemble translated value chunks for batch NN into derived-ux/i18n_zh_en/part_NN.json.

Usage: python3 derived-ux/assemble_part.py <NN 01..11>
Reads /tmp/bi_batches/batch_<NN>.json (ordered list of source strings) and
/tmp/part_<NN>_c1.json, c2.json, ... (ordered arrays of English strings).
"""
import glob
import json
import pathlib
import re
import sys

CJK = re.compile(r"[\u4e00-\u9fff]")


def main():
    nn = sys.argv[1].zfill(2)
    batch_path = pathlib.Path(f"/tmp/bi_batches/batch_{nn}.json")
    batch = json.loads(batch_path.read_text(encoding="utf-8"))
    chunk_files = sorted(glob.glob(f"/tmp/part_{nn}_c*.json"), key=lambda p: int(re.search(r"_c(\d+)\.json$", p).group(1)))
    if not chunk_files:
        print(f"NO CHUNKS FOUND for part {nn} (expected /tmp/part_{nn}_c1.json, ...)")
        raise SystemExit(1)
    values = []
    for cf in chunk_files:
        arr = json.loads(pathlib.Path(cf).read_text(encoding="utf-8"))
        if not isinstance(arr, list):
            print(f"{cf} is not a JSON array")
            raise SystemExit(1)
        values.extend(arr)

    errors = []
    if len(values) != len(batch):
        errors.append(f"Count mismatch: expected {len(batch)} values (for {len(batch)} keys), got {len(values)}")
    else:
        bad_idx = []
        for i, (k, v) in enumerate(zip(batch, values)):
            if not isinstance(v, str) or not v.strip():
                bad_idx.append((i, "empty/non-string", v))
                continue
            if v.lstrip().startswith(("{", "[")) and v.rstrip().endswith(("}", "]")) and len(v) > 2 and (v.strip().startswith('{"') or v.strip().startswith('["')):
                bad_idx.append((i, "looks-like-json-object", v[:60]))
                continue
            outside = re.sub(r"[「『][^」』]*[」』]", "", v)
            cjk_out = len(CJK.findall(outside))
            if cjk_out > 0:
                bad_idx.append((i, f"CJK outside 「」 ({cjk_out} chars)", outside[:80]))
            if v.strip() in ("TODO", "TBD", "...", "N/A") or v.strip() == k.strip():
                if CJK.search(v):
                    bad_idx.append((i, "untranslated same-as-source", v[:60]))
        if bad_idx:
            errors.append(f"{len(bad_idx)} invalid values; first 15: {bad_idx[:15]}")

    if errors:
        print(f"ASSEMBLY FAILED for part {nn}:")
        for e in errors:
            print(" -", e)
        # Also show alignment hint if count mismatched: dump expected indices lengths
        if len(values) != len(batch):
            print("Batch length histogram (first 20 indices):", [(i, len(k), k[:35]) for i, k in enumerate(batch[:20])])
        raise SystemExit(1)

    out_dir = pathlib.Path("derived-ux/i18n_zh_en")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"part_{nn}.json"
    out_path.write_text(json.dumps(dict(zip(batch, values)), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK part {nn}: {len(values)} translations written to {out_path}")


if __name__ == "__main__":
    main()

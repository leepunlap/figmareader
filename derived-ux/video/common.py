# -*- coding: utf-8 -*-
"""Shared schema helpers for the Aimeee video script series."""

SHOT_KINDS = {
    "live-action": ("實拍情境", "Live action"),
    "screen-record": ("屏幕錄製（Capacitor 實錄）", "Screen recording (live Capacitor)"),
    "figma-compare": ("Figma 設計稿對照錄製", "Figma design comparison capture"),
    "split": ("實拍＋手機畫面分屏", "Split screen: live action + phone UI"),
    "motion": ("動畫字卡／規格示意", "Motion card / spec illustration"),
}


def S(sec, kind, visual, vo_zh, cap_zh, cap_en, vo_en="", slugs=None, routes=None, spec_only=False, dialogue=None, sound=""):
    return {
        "sec": int(sec),
        "kind": kind,
        "visual": visual,
        "vo_zh": vo_zh,
        "vo_en": vo_en or "",
        "cap_zh": cap_zh,
        "cap_en": cap_en,
        "slugs": list(slugs or []),
        "routes": list(routes or []),
        "spec_only": bool(spec_only),
        "dialogue": list(dialogue or []),
        "sound": sound or "",
    }


def D(who, zh, en):
    return {"who": who, "zh": zh, "en": en}


def mmss(sec):
    m = sec // 60
    s = sec % 60
    return f"{m:02d}:{s:02d}"


def timecode_ranges(ep):
    t = 0
    out = []
    for i, sc in enumerate(ep["shots"], 1):
        a, b = t, t + sc["sec"]
        out.append((i, a, b, mmss(a), mmss(b)))
        t = b
    return out, t

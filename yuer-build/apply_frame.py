#!/usr/bin/env python3
"""Apply the unified 390x844 phone frame to pristine yuer-build/yuer-*.html."""
import math
import re
from pathlib import Path

D = Path(__file__).resolve().parent
SLUGS = ['yuer-babyhome', 'yuer-pregnancy', 'yuer-milestones'] + [f'yuer-p{i:02d}' for i in range(1, 16)]
VOID = {'img', 'br', 'hr', 'input', 'meta', 'link'}

BACK_HTML = ('<div style="left:16px;top:52px;width:44px;height:44px;border-radius:50%;background:#fff">'
             '<svg width="10" height="18" viewBox="0 0 10 18" style="left:17px;top:13px">'
             '<path d="M9 1L1 9l8 8" fill="none" stroke="#1a1a1a" stroke-width="2.4" '
             'stroke-linecap="round" stroke-linejoin="round"/></svg></div>')

BOTBAR_HTML = '''  <div class="yuer-botbar" role="navigation" aria-label="主導航">
    <img class="ybb-dog" src="assets/fonts/yuer-nav-dog.png" alt="">
    <img class="ybb-ic" src="assets/fonts/yuer-p09-ic-home.png" style="left:33px" alt="">
    <div class="ybb-lbl" style="left:26.75px">首頁</div>
    <img class="ybb-ic" src="assets/fonts/yuer-p09-ic-find.png" style="left:101px" alt="">
    <div class="ybb-lbl" style="left:95px">發現</div>
    <img class="ybb-ic" src="assets/fonts/yuer-p09-ic-task.png" style="left:260px" alt="">
    <div class="ybb-lbl" style="left:254.7px">任務</div>
    <img class="ybb-ic" src="assets/fonts/yuer-p09-ic-mine.png" style="left:328px" alt="">
    <div class="ybb-lbl" style="left:323px">我嘅</div>
    <div class="ybb-home" aria-hidden="true"></div>
  </div>'''


def split_direct_children(body):
    res = []
    depth = 0
    toks = list(re.finditer(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)([^>]*)>', body))
    for i, tm in enumerate(toks):
        closing, tag, attrs = tm.group(1), tm.group(2).lower(), tm.group(3)
        selfclose = attrs.rstrip().endswith('/') or tag in VOID
        if not closing:
            if depth == 0:
                if selfclose:
                    end = tm.end()
                else:
                    d, j = 1, i + 1
                    while j < len(toks) and d > 0:
                        tj = toks[j]
                        ttag = tj.group(2).lower()
                        sc = tj.group(3).rstrip().endswith('/') or ttag in VOID
                        if not tj.group(1):
                            if not sc:
                                d += 1
                        else:
                            d -= 1
                        j += 1
                    end = toks[j - 1].end()
                res.append((tm.start(), end, body[tm.start():end], tag, attrs))
            if not selfclose:
                depth += 1
        else:
            depth -= 1
    return res


def num_prop(style, name):
    m = re.search(r'(?<![\w-])' + name + r':\s*([0-9.]+)(?:px)?(?![0-9])', style)
    return float(m.group(1)) if m else None


def set_prop(style, name, val):
    s = str(int(val)) if float(val).is_integer() else str(round(float(val), 2))
    if re.search(r'(?<![\w-])' + name + r':', style):
        return re.sub(r'(?<![\w-])' + name + r':\s*[0-9.]+(?:px)?', f'{name}:{s}px', style, count=1)
    return f'{name}:{s}px;' + style


def set_inline_style(tag_html, fn):
    def repl(m):
        return 'style="' + fn(m.group(1)) + '"'
    new, n = re.subn(r'style="([^"]*)"', repl, tag_html, count=1)
    if n == 0:
        new = tag_html.replace('>', f' style="{fn("")}">', 1)
    return new


def style_of(html):
    m = re.search(r'style="([^"]*)"', html)
    return m.group(1) if m else ''


def est_height(style):
    h = num_prop(style, 'height')
    if h is not None:
        return h
    lh = num_prop(style, 'line-height')
    if lh is not None:
        return lh
    fs = num_prop(style, 'font-size')
    return (fs * 1.4) if fs is not None else 16.0


def apply(slug, t):
    if 'yuer-frame.css' not in t:
        t = t.replace('</head>', '<link rel="stylesheet" href="yuer-frame.css">\n</head>', 1)

    div_start = t.index('<div class="yuer"')
    bopen_end = t.index('>', div_start) + 1
    bclose_start = t.rindex('</div>\n</body>')
    open_tag = t[div_start:bopen_end]
    body = t[bopen_end:bclose_start]
    kids = split_direct_children(body)

    cats = {'hbg': [], 'back': [], 'title': [], 'sub': [], 'nav': [], 'content': []}
    for st, en, html, tag, attrs in kids:
        st_m = re.search(r'style="([^"]*)"', attrs)
        style = st_m.group(1) if st_m else ''
        top = num_prop(style, 'top')
        top_v = top or 0.0
        txt = re.sub(r'<[^>]+>', '', html).strip()
        src_m = re.search(r'src="([^"]+)"', attrs)
        src = src_m.group(1) if src_m else ''

        if (txt in ('首頁', '發現', '任務', '我嘅') and top is not None and top >= 840) or \
           (re.search(r'-(nav|dog|ic-home|ic-find|ic-task|ic-mine)\.png$', src) and top is not None and top >= 770) or \
           (top in (824, 1134) and 'height:56px' in style and 'width:390px' in style and 'background:#fff' in style and not txt):
            cats['nav'].append(html)
            continue
        if (top == 0 and 'width:390px' in style and ('-head.png' in src or 'height:106px' in style)) or 'yuer__head' in (re.search(r'class="([^"]+)"', attrs).group(1) if 'class="' in attrs else ''):
            cats['hbg'].append(html)
        elif (top == 17 and 'width:44px' in style and 'border-radius:50%' in style):
            cats['back'].append(html)
        elif top in (24, 25, 26) and ('font-size:20px' in style or 'font-size:19px' in style):
            cats['title'].append(html)
        elif top == 58 and 'font-size:13px' in style:
            cats['sub'].append(html)
        else:
            cats['content'].append(html)

    assert len(cats['title']) == 1 and len(cats['sub']) == 1, (slug, len(cats['title']), len(cats['sub']))

    if slug == 'yuer-p01':
        bg_new = None
        others = []
        for html in cats['content'] + cats['title'] + cats['sub']:
            st = style_of(html)
            new_top = num_prop(st, 'top') + 40
            nh = set_inline_style(html, lambda s, nt=new_top: set_prop(s, 'top', nt))
            if '-bg.png' in html:
                inner_img = re.sub(r'style="[^"]*"', 'style="position:absolute;left:0;top:0;width:390px;height:900px"', nh, count=1)
                bg_new = ('<div style="position:absolute;left:0;top:40px;width:390px;height:804px;overflow:hidden">'
                          + inner_img + '</div>')
            else:
                others.append(nh)
        root_new = set_inline_style(open_tag, lambda s: set_prop(s, 'height', 844))
        inner = '\n  ' + bg_new + '\n  ' + '\n  '.join(others) + '\n\n'
        return t[:div_start] + root_new + inner + t[bclose_start:]

    back_html = cats['back'][0] if cats['back'] else BACK_HTML
    back_html = set_inline_style(back_html, lambda s: set_prop(set_prop(s, 'top', 52), 'left', 16))
    title_html = set_inline_style(cats['title'][0], lambda s: set_prop(set_prop(set_prop(s, 'top', 62), 'left', 68), 'line-height', 24))
    sub_html = set_inline_style(cats['sub'][0], lambda s: set_prop(set_prop(set_prop(s, 'top', 92), 'left', 68), 'line-height', 16))
    light_cls = ' yuer-topbar--light' if slug == 'yuer-p11' else ''
    topbar = f'  <div class="yuer-topbar{light_cls}">\n    {back_html}\n    {title_html}\n    {sub_html}\n  </div>'

    content = []
    for html in cats['content']:
        st = style_of(html)
        top = num_prop(st, 'top')
        assert top is not None, (slug, html[:80])
        content.append((top, st, html))
    min_ctop = min(x[0] for x in content)
    delta = 136.0 - min_ctop
    max_bot = max(top + delta + est_height(st) for (top, st, _) in content)

    new_bodies = []
    for (top, st, html) in content:
        nt = top + delta
        new_bodies.append(set_inline_style(html, lambda s, nt=nt: set_prop(s, 'top', nt)))

    has_botbar = slug != 'yuer-p11'
    reserve = 110 if has_botbar else 40
    doc_h = max(844, math.ceil(max_bot + reserve))
    root_new = set_inline_style(open_tag, lambda s: set_prop(s, 'height', doc_h))

    inner = '\n\n' + topbar + '\n\n  ' + '\n\n  '.join(new_bodies) + '\n\n'
    if has_botbar:
        inner += BOTBAR_HTML + '\n\n'
    return t[:div_start] + root_new + inner + t[bclose_start:]


def main():
    for slug in SLUGS:
        p = D / f'{slug}.html'
        p.write_text(apply(slug, p.read_text(encoding='utf-8')), encoding='utf-8')
        print('updated', slug)


if __name__ == '__main__':
    main()

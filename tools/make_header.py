"""プロフィール README のドット絵の SVG（動く）を作る。
使い方：python3 make_header.py <出力フォルダー>   → header.svg（名前と路線図）、company.svg（AI カンパニー）
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/opentype/unifont/unifont_jp.otf"
AGENTS = Path.home() / "ai-company/agents.json"
NAVY, INK, YEL, PINK, GRAY, LIGHT = "#1F4E79", "#111111", "#F2C230", "#E07A8F", "#59636E", "#E2E6E8"
W = 840


def bitmap(text, size=16):
    font = ImageFont.truetype(FONT, size)
    w = int(font.getlength(text)) + 2
    img = Image.new("1", (w, size + 2), 0)
    ImageDraw.Draw(img).text((0, 0), text, font=font, fill=1)
    return w - 2, {(x, y) for x in range(w) for y in range(size + 2) if img.getpixel((x, y))}


def rects(pix, x0, y0, s, color, cls=""):
    """ドットの集合を rect にする。横に続くドットは 1 本にまとめる。"""
    out, rows = [], {}
    for x, y in pix:
        rows.setdefault(y, []).append(x)
    for y, xs in rows.items():
        xs.sort(); start = prev = xs[0]
        for x in xs[1:] + [None]:
            if x is None or x != prev + 1:
                out.append(f'<rect x="{x0+start*s}" y="{y0+y*s}" width="{(prev-start+1)*s}" height="{s}"/>')
                start = x
            prev = x
    c = f' class="{cls}"' if cls else ""
    return f'<g fill="{color}"{c}>{"".join(out)}</g>'


def text(t, x, y, s, color):
    w, pix = bitmap(t)
    return rects(pix, x, y, s, color), w * s


def typed(t, x0, y0, s, color, t0, dt):
    """1 文字ずつ現れる文字列。返り値：(SVG, 右端の x)"""
    parts, x = [], x0
    for i, ch in enumerate(t):
        w, pix = bitmap(ch)
        if pix:
            parts.append(f'<g class="ty" style="animation-delay:{t0+i*dt:.2f}s">{rects(pix, x, y0, s, color)}</g>')
        x += w * s
    return "".join(parts), x


def sprite(rows, x0, y0, s, color, cls=""):
    pix = {(x, y) for y, r in enumerate(rows) for x, c in enumerate(r) if c == "#"}
    return rects(pix, x0, y0, s, color, cls)


BOT = ["..####..", ".######.", ".#.##.#.", ".######.", "..####..", ".######.", "#.####.#"]
LEGS = (["..#..#.."], [".#....#."])
TRAIN = ["..####################..",
         ".#....#....#....#.....#.",
         ".#....#....#....#.....##",
         ".######################.",
         ".######################.",
         "..##..............##...."]
CSS = ("<style>"
       ".ty{opacity:0;animation:ty .1s steps(1,end) forwards}@keyframes ty{to{opacity:1}}"
       ".bl{animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}"
       ".f1{animation:f1 .5s steps(1) infinite}.f2{animation:f2 .5s steps(1) infinite}"
       "@keyframes f1{50%{opacity:0}}@keyframes f2{0%{opacity:0}50%{opacity:1}}"
       "{extra}"
       "@media (prefers-reduced-motion:reduce){*{animation:none!important}.ty{opacity:1}}"
       "</style>")


def svg(h, body, extra="", label=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{label}">{CSS.replace("{extra}", extra)}'
            f'<rect width="{W}" height="{h}" fill="#fff"/>{body}</svg>')


def bot(x, y, color, s=4, walk=0, dur=6, delay=0):
    """足を動かすロボット。walk>0 なら左右に walk px 往復する（ピコピコと 1 ドットずつ）。"""
    a = sprite(BOT + LEGS[0], 0, 0, s, color, "f1")
    b = sprite(BOT + LEGS[1], 0, 0, s, color, "f2")
    g = f'<g transform="translate({x} {y})">{{}}</g>'
    if not walk:
        return g.format(a + b)
    name = f"w{x}{y}"
    kf = f"@keyframes {name}{{0%,10%{{transform:translateX(0)}}50%,60%{{transform:translateX({walk}px)}}}}"
    inner = (f'<g style="animation:{name} {dur}s steps({max(walk//s, 1)}) {delay}s infinite">{a}{b}</g>')
    return g.format(inner), kf


def header():
    body, kfs = [], []
    name, xe = typed("仲谷茉桜", 36, 20, 6, NAVY, 0.3, 0.35)
    body += [name, f'<rect class="bl" x="{xe+8}" y="26" width="18" height="96" fill="{PINK}"/>']
    body.append(typed("Mao Nakatani", xe + 44, 90, 2, GRAY, 1.8, 0.05)[0])
    body.append(typed("電気通信大学大学院 情報・ネットワーク工学専攻", 40, 134, 2, INK, 2.4, 0.04)[0])
    body.append(typed("藤田研究室 修士1年", 40, 170, 2, INK, 3.4, 0.05)[0])
    # 路線図：黒い線に駅を 4 つ。電車が駅ごとに止まりながら走る
    ly = 236
    stations = [(80, "電通大"), (300, "Storyline可視化"), (540, "人とAI"), (760, "AIカンパニー")]
    body.append(f'<rect x="30" y="{ly}" width="{W-60}" height="8" fill="{INK}"/>')
    for sx, label in stations:
        body.append(f'<rect x="{sx-10}" y="{ly-6}" width="20" height="20" fill="{INK}"/>'
                    f'<rect x="{sx-6}" y="{ly-2}" width="12" height="12" fill="#fff"/>')
        t, tw = text(label, 0, 0, 1, INK)
        body.append(f'<g transform="translate({sx - tw//2} {ly+20})">{t}</g>')
    tr_w, s = 24 * 3, 3
    # 駅に電車の中央を合わせる位置
    xs = [sx - tr_w // 2 for sx, _ in stations]
    total, seg = 16.0, []
    for i, x in enumerate(xs):  # 停車 → 次の駅へ移動
        a, b = i * 25, i * 25 + 8
        seg.append(f"{a}%,{b}%{{transform:translateX({x}px)}}")
    seg.append(f"100%{{transform:translateX({xs[0]}px)}}")
    kfs.append("@keyframes tr{" + "".join(seg) + "}")
    train = sprite(TRAIN, 0, 0, s, YEL) + sprite(["".join("#" if c == "#" and r in (1, 2) else "." for c in row)
                                                   for r, row in enumerate(TRAIN)], 0, 0, s, INK)
    body.append(f'<g style="animation:tr {total}s steps(40) infinite"><g transform="translate(0 {ly-20})">{train}</g></g>')
    return svg(276, "".join(body), "".join(kfs), "仲谷茉桜 Mao Nakatani 電気通信大学大学院 藤田研究室 修士1年")


def company():
    ag = {a["id"]: a for a in json.loads(AGENTS.read_text())["agents"]}
    body, kfs = [], []
    title, _ = text("AIカンパニー", 24, 10, 2, NAVY)
    body.append(title)
    bx, bw, fh, top = 20, 720, 92, 56
    floors = [  # 部屋の名前と、そこにいる社員（id）
        [("研究統括室", ["claude"]), ("学術審査室", ["codex"]), ("文献資料室", ["antigravity"])],
        [("研究開発室", ["sonnet", "haiku"]), ("品質保証室", ["copilot"]), ("計算機室", [])],
        [("受付・ロビー", ["grok", "guard"]), ("人事室", ["hr"]), ("廊下", ["cleaner"])],
    ]
    rw = bw // 3
    body.append(f'<rect x="{bx-4}" y="{top-4}" width="{bw+8}" height="{fh*3+8}" fill="{INK}"/>'
                f'<rect x="{bx}" y="{top}" width="{bw}" height="{fh*3}" fill="#fff"/>')
    n = 0
    for fi, rooms in enumerate(floors):
        fy = top + fi * fh
        if fi:
            body.append(f'<rect x="{bx}" y="{fy-2}" width="{bw}" height="4" fill="{INK}"/>')
        for ri, (label, ids) in enumerate(rooms):
            rx = bx + ri * rw
            if ri:
                body.append(f'<rect x="{rx-2}" y="{fy}" width="4" height="{fh-34}" fill="{INK}"/>')  # 下はドア
            t, _ = text(label, rx + 8, fy + 6, 1, GRAY)
            body.append(t)
            floor_y = fy + fh - 2
            if label == "計算機室":  # ラックの表示灯が点滅する
                for k in range(3):
                    x0 = rx + 40 + k * 44
                    body.append(f'<rect x="{x0}" y="{fy+30}" width="28" height="{fh-34}" fill="{LIGHT}"/>')
                    for j in range(4):
                        c = ["#33b8d6", "#86A88B", YEL][(j + k) % 3]
                        body.append(f'<rect class="bl" x="{x0+6+(j%2)*10}" y="{fy+38+j*10}" width="6" height="4" '
                                    f'fill="{c}" style="animation-delay:{(j*k)%5*0.2:.1f}s"/>')
            elif label not in ("廊下",):  # 机と画面
                body.append(f'<rect x="{rx+rw-92}" y="{floor_y-22}" width="64" height="6" fill="{LIGHT}"/>'
                            f'<rect x="{rx+rw-80}" y="{floor_y-42}" width="28" height="18" fill="{NAVY}"/>'
                            f'<rect class="bl" x="{rx+rw-76}" y="{floor_y-38}" width="12" height="4" fill="{YEL}" '
                            f'style="animation-delay:{n*0.3:.1f}s"/>')
            for k, aid in enumerate(ids):
                a = ag[aid]
                x = rx + 16 + k * 44
                walk = rw - 150 if label != "廊下" else rw - 56
                r = bot(x, floor_y - 32, a["color"], walk=walk if k == 0 else 0, dur=7 + n % 4, delay=-n * 1.3)
                if isinstance(r, tuple):
                    body.append(r[0]); kfs.append(r[1])
                else:
                    body.append(r)
                n += 1
    # エレベーター：右の縦の通路を 1 ドットずつ上下する
    ex = bx + bw + 16
    body.append(f'<rect x="{ex}" y="{top-4}" width="56" height="{fh*3+8}" fill="{INK}"/>'
                f'<rect x="{ex+4}" y="{top}" width="48" height="{fh*3}" fill="{LIGHT}"/>')
    stops = [top + 4 + i * fh for i in range(3)]
    kfs.append("@keyframes ev{0%,15%{transform:translateY(" + f"{stops[2]}px)}}" +
               f"33%,48%{{transform:translateY({stops[1]}px)}}66%,81%{{transform:translateY({stops[0]}px)}}"
               f"100%{{transform:translateY({stops[2]}px)}}}}")
    body.append(f'<g style="animation:ev 12s steps(30) infinite"><rect x="{ex+8}" y="0" width="40" height="{fh-8}" '
                f'fill="#fff" stroke="{INK}" stroke-width="4"/>{bot(ex + 12, fh - 44, ag["claude"]["color"], s=4)}</g>')
    return svg(top + fh * 3 + 20, "".join(body), "".join(kfs), "AIカンパニーの社員が働く様子")


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    for name, f in (("header.svg", header), ("company.svg", company)):
        s = f()
        assert s.count("<svg") == 1 and "NaN" not in s, name
        (out / name).write_text(s)
        print(name, len(s) // 1024, "KB")

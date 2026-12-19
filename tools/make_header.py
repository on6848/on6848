"""プロフィール README のドット絵の SVG（動く）を作る。GitHub Actions が 1 時間ごとに実行する。
使い方：python3 tools/make_header.py           → assets/header.svg（名前と路線図）、assets/company.svg（AI カンパニー）
        python3 tools/make_header.py --check   → 時間帯・天気・状態の組み合わせで作れるかを確かめる（書き出さない）
連動するもの：
  時刻（日本時間）      … 空の色、太陽と月、夜は作業中でない社員が帰る
  天気（調布、Open-Meteo）… 雨・雪・雲、気温
  社員の状態（公開中の研究所の API）… 作業中の社員だけが歩き、画面が光る。エラーは赤い「!」
  予定の忙しさ（assets/status.json、PC が書く）… 電車の種別（各停・快速・急行）と速さ
"""
import json, os, sys, urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = next(p for p in ["/usr/share/fonts/opentype/unifont/unifont_jp.otf",
                        "/usr/share/fonts/opentype/unifont/unifont.otf"] if Path(p).exists())
WEATHER_URL = ("https://api.open-meteo.com/v1/forecast?latitude=35.657&longitude=139.543"
               "&current=weather_code,temperature_2m&timezone=Asia%2FTokyo")
STATE_URL = "https://ai-lab.tail4c9dd2.ts.net/api/agents"
ACTIVE = {"working", "running"}
NAVY, INK, YEL, PINK, GRAY, LIGHT, RED = "#1F4E79", "#111111", "#F2C230", "#E07A8F", "#59636E", "#E2E6E8", "#D64545"
SKY = {"朝": "#DCEBF5", "昼": "#CFE6F7", "夕": "#F6D9C4", "夜": "#1F2A44"}
W = 840


# ---------- 入力 ----------
def fetch(url):
    try:
        with urllib.request.urlopen(url, timeout=15) as r:
            return json.load(r)
    except Exception as e:  # 取れなければ連動なしで描く
        print("取得できない:", url, e, file=sys.stderr)
        return None


def weather_kind(code):
    if code is None: return "不明"
    if code in (71, 73, 75, 77, 85, 86): return "雪"
    if 51 <= code <= 67 or 80 <= code <= 82 or code >= 95: return "雨"
    if code in (2, 3, 45, 48): return "くもり"
    return "晴れ"


def context():
    now = datetime.now(ZoneInfo("Asia/Tokyo"))
    if os.environ.get("PROFILE_NOW"):
        now = datetime.fromisoformat(os.environ["PROFILE_NOW"]).replace(tzinfo=ZoneInfo("Asia/Tokyo"))
    h = now.hour
    period = "朝" if 5 <= h < 10 else "昼" if h < 16 else "夕" if h < 19 else "夜"
    w = fetch(WEATHER_URL) or {}
    cur = w.get("current", {})
    st = (fetch(STATE_URL) or {}).get("permanent", {})
    states = {k: v.get("state") for k, v in st.items()}
    events = None
    sp = ROOT / "assets/status.json"
    if sp.exists():
        s = json.loads(sp.read_text())
        if s.get("date") == now.strftime("%Y-%m-%d"):
            events = s.get("events")
    return {"now": now, "period": period, "weather": weather_kind(cur.get("weather_code")),
            "temp": cur.get("temperature_2m"), "states": states, "events": events}


# ---------- ドットの部品 ----------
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


def typed(t, x0, y0, s, color, t0, dt, bg="#fff"):
    """1 文字ずつ現れる文字列。文字の上の覆いを 1 文字分ずつ右へずらして見せる。返り値：(SVG, 右端の x)"""
    w, pix = bitmap(t)
    width, h = w * s, 18 * s
    name = f"cv{x0}_{y0}"
    cover = (f'<svg x="{x0}" y="{y0}" width="{width}" height="{h}"><rect width="{width}" height="{h}" fill="{bg}" '
             f'style="animation:{name} {dt*len(t):.2f}s steps({len(t)}) {t0}s forwards"/></svg>'
             f'<style>@keyframes {name}{{to{{transform:translateX({width}px)}}}}</style>')
    return rects(pix, x0, y0, s, color) + cover, x0 + width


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
SUN = ["...#..#...", "#..####..#", "..######..", ".########.", ".########.", "..######..", "#..####..#", "...#..#..."]
MOON = ["..####..", ".###....", "###.....", "###.....", "###.....", ".###....", "..####.."]
CLOUD = ["...####.....", ".########...", "###########.", "############"]
CSS = ("<style>"
              ".bl{animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}"
       ".f1{animation:f1 .5s steps(1) infinite}.f2{animation:f2 .5s steps(1) infinite}"
       "@keyframes f1{50%{opacity:0}}@keyframes f2{0%{opacity:0}50%{opacity:1}}"
       "{extra}"
       "@media (prefers-reduced-motion:reduce){*{animation:none!important}svg svg{display:none}}"
       "</style>")


def svg(h, body, extra="", label="", bg="#fff"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{label}">{CSS.replace("{extra}", extra)}'
            f'<rect width="{W}" height="{h}" fill="{bg}"/>{body}</svg>')


def bot(x, y, color, s=4, walk=0, dur=6, delay=0):
    """ロボット。walk>0 なら足を動かして左右に walk px 往復する（1 ドットずつ）。返り値：(SVG, keyframes)"""
    if not walk:
        return f'<g transform="translate({x} {y})">{sprite(BOT + LEGS[0], 0, 0, s, color)}</g>', ""
    a = sprite(BOT + LEGS[0], 0, 0, s, color, "f1")
    b = sprite(BOT + LEGS[1], 0, 0, s, color, "f2")
    name = f"w{x}_{y}"
    kf = f"@keyframes {name}{{0%,10%{{transform:translateX(0)}}50%,60%{{transform:translateX({walk}px)}}}}"
    return (f'<g transform="translate({x} {y})"><g style="animation:{name} {dur}s steps({max(walk//s, 1)}) '
            f'{delay}s infinite">{a}{b}</g></g>'), kf


# ---------- 見出し（名前と路線図） ----------
DIA = [(0, "各停", 24.0), (1, "快速", 16.0), (3, "急行", 9.0)]  # 予定の件数の下限、種別、1 周の秒数


def header(ctx):
    body, kfs = [], []
    name, xe = typed("仲谷茉桜", 36, 20, 6, NAVY, 0.3, 0.35)
    body += [name, f'<rect class="bl" x="{xe+8}" y="26" width="18" height="96" fill="{PINK}"/>']
    body.append(typed("Mao Nakaya", xe + 44, 90, 2, GRAY, 1.8, 0.05)[0])
    body.append(typed("電気通信大学大学院 情報・ネットワーク工学専攻", 40, 134, 2, INK, 2.4, 0.04)[0])
    body.append(typed("藤田研究室 修士1年", 40, 170, 2, INK, 3.4, 0.05)[0])
    ev = ctx["events"]
    kind, total = next((k, t) for n, k, t in reversed(DIA) if ev is not None and ev >= n) if ev is not None else ("各停", 24.0)
    t, _ = text(f"今日のダイヤ：{kind}", 520, 178, 1, PINK if kind == "急行" else GRAY)
    body.append(t)
    ly = 236
    stations = [(80, "電通大"), (300, "Storyline可視化"), (540, "人とAI"), (760, "AIカンパニー")]
    body.append(f'<rect x="30" y="{ly}" width="{W-60}" height="8" fill="{INK}"/>')
    for sx, label in stations:
        body.append(f'<rect x="{sx-10}" y="{ly-6}" width="20" height="20" fill="{INK}"/>'
                    f'<rect x="{sx-6}" y="{ly-2}" width="12" height="12" fill="#fff"/>')
        t, tw = text(label, 0, 0, 1, INK)
        body.append(f'<g transform="translate({sx - tw//2} {ly+20})">{t}</g>')
    s, tr_w = 3, 24 * 3
    xs = [sx - tr_w // 2 for sx, _ in stations]
    # 各停は全駅に長く止まる、急行は始発と終点だけ短く止まる
    stops = {"各停": [0, 1, 2, 3], "快速": [0, 2, 3], "急行": [0, 3]}[kind]
    seg = []
    for i, x in enumerate(xs):
        a = i * 25
        seg.append(f"{a}%,{a + (8 if i in stops else 0)}%{{transform:translateX({x}px)}}")
    seg.append(f"100%{{transform:translateX({xs[0]}px)}}")
    kfs.append("@keyframes tr{" + "".join(seg) + "}")
    color = {"各停": YEL, "快速": "#3E9C8F", "急行": RED}[kind]
    win = ["".join("#" if c == "#" and r in (1, 2) else "." for c in row) for r, row in enumerate(TRAIN)]
    train = sprite(TRAIN, 0, 0, s, color) + sprite(win, 0, 0, s, INK)
    body.append(f'<g style="animation:tr {total}s steps(48) infinite"><g transform="translate(0 {ly-20})">{train}</g></g>')
    return svg(276, "".join(body), "".join(kfs), f"仲谷茉桜 Mao Nakaya 電気通信大学大学院 藤田研究室 修士1年 今日のダイヤ {kind}")


# ---------- AI カンパニー ----------
FLOORS = [  # 部屋の名前と、そこにいる社員（id）
    [("研究統括室", ["claude"]), ("学術審査室", ["codex"]), ("文献資料室", ["antigravity"])],
    [("研究開発室", ["sonnet", "haiku"]), ("品質保証室", ["copilot"]), ("計算機室", [])],
    [("受付・ロビー", ["grok", "guard"]), ("人事室", ["hr"]), ("廊下", ["cleaner"])],
]
STAFF = {"guard", "cleaner"}  # 夜も残る


def weather_layer(kind, night, w, h):
    """建物の後ろに描く雨・雪・雲。"""
    out, kfs = [], []
    if kind in ("雨", "雪"):
        snow = kind == "雪"
        c = "#F7F8F8" if snow else ("#9FB6D0" if night else "#789CB7")
        kfs.append(f"@keyframes fall{{from{{transform:translateY(-{h}px)}}to{{transform:translateY(0)}}}}")
        for i in range(48):
            x = (i * 97) % w
            y = (i * 53) % h
            dur = (6 if snow else 1.6) + (i % 5) * 0.2
            r = '<rect width="6" height="6"/>' if snow else '<rect width="2" height="10"/>'
            out.append(f'<g style="animation:fall {dur:.1f}s steps({12 if snow else 8}) {-(i%7)*0.3:.1f}s infinite">'
                       f'<g transform="translate({x} {y})" fill="{c}">{r}</g><g transform="translate({x} {y+h})" '
                       f'fill="{c}">{r}</g></g>')
    if kind in ("くもり", "雨", "雪"):
        c = "#8A93A0" if night else "#FFFFFF"
        kfs.append(f"@keyframes drift{{from{{transform:translateX(-80px)}}to{{transform:translateX({w}px)}}}}")
        for i, (y, dur) in enumerate([(14, 60), (40, 90), (22, 75)]):
            out.append(f'<g style="animation:drift {dur}s steps({dur}) {-i*25}s infinite">{sprite(CLOUD, 0, y, 5, c)}</g>')
    return "".join(out), "".join(kfs)


def company(ctx):
    ag = {a["id"]: a for a in json.loads((ROOT / "assets/agents.json").read_text())}
    night = ctx["period"] == "夜"
    states = ctx["states"]
    fg = "#FFFFFF" if night else NAVY
    bx, bw, fh, top = 40, 660, 92, 84
    H = top + fh * 3 + 28
    body, kfs = [], []
    wl, wk = weather_layer(ctx["weather"], night, W, H)
    body.append(wl); kfs.append(wk)
    # 太陽・月と、日時・天気の表示
    if ctx["weather"] == "晴れ":  # 太陽と月は晴れの時だけ
        body.append(sprite(MOON, 776, 18, 5, "#F2E6A0") if night else sprite(SUN, 766, 14, 5, "#F2B630"))
    title, tw = text("AIカンパニー", bx, 18, 2, fg)
    body.append(title)
    temp = f" {ctx['temp']:.0f}°C" if ctx["temp"] is not None else ""
    info = f"{ctx['now']:%m/%d %H:%M} 調布 {ctx['weather']}{temp}"
    t, _ = text(info, bx + tw + 24, 34, 1, fg)
    body.append(t)
    # 地面と建物（室内は夜も明るい）
    body.append(f'<rect x="0" y="{top+fh*3+4}" width="{W}" height="{H}" fill="#fff"/>'
                f'<rect x="0" y="{top+fh*3+4}" width="{W}" height="4" fill="{INK}"/>')
    rw = bw // 3
    body.append(f'<rect x="{bx-4}" y="{top-4}" width="{bw+8}" height="{fh*3+8}" fill="{INK}"/>'
                f'<rect x="{bx}" y="{top}" width="{bw}" height="{fh*3}" fill="#fff"/>')
    n = 0
    for fi, rooms in enumerate(FLOORS):
        fy = top + fi * fh
        if fi:
            body.append(f'<rect x="{bx}" y="{fy-2}" width="{bw}" height="4" fill="{INK}"/>')
        for ri, (label, ids) in enumerate(rooms):
            rx = bx + ri * rw
            floor_y = fy + fh - 2
            if ri:
                body.append(f'<rect x="{rx-2}" y="{fy}" width="4" height="{fh-34}" fill="{INK}"/>')  # 下はドア
            body.append(text(label, rx + 8, fy + 6, 1, GRAY)[0])
            if label == "計算機室":  # ラックの表示灯が点滅する
                for k in range(3):
                    x0 = rx + 36 + k * 44
                    body.append(f'<rect x="{x0}" y="{fy+30}" width="28" height="{fh-34}" fill="{LIGHT}"/>')
                    for j in range(4):
                        c = ["#33b8d6", "#86A88B", YEL][(j + k) % 3]
                        body.append(f'<rect class="bl" x="{x0+6+(j%2)*10}" y="{fy+38+j*10}" width="6" height="4" '
                                    f'fill="{c}" style="animation-delay:{(j*k)%5*0.2:.1f}s"/>')
                continue
            busy_room = any(states.get(a) in ACTIVE for a in ids)
            if label != "廊下":  # 机と画面。作業中の社員がいる部屋だけ画面が光る
                body.append(f'<rect x="{rx+rw-92}" y="{floor_y-22}" width="64" height="6" fill="{LIGHT}"/>'
                            f'<rect x="{rx+rw-80}" y="{floor_y-42}" width="28" height="18" fill="{NAVY}"/>')
                if busy_room:
                    body.append(f'<rect class="bl" x="{rx+rw-76}" y="{floor_y-38}" width="12" height="4" fill="{YEL}" '
                                f'style="animation-delay:{n*0.3:.1f}s"/>')
            for k, aid in enumerate(ids):
                st = states.get(aid)
                active = st in ACTIVE or aid in STAFF  # 清掃と警備は常に巡回する
                if night and not active:
                    continue  # 夜は作業中でない社員が帰る
                x = rx + 16 + k * 44
                walk = ((rw - 56 if label == "廊下" else rw - 150) - k * 44) if active else 0
                svg_bot, kf = bot(x, floor_y - 32, ag[aid]["color"], walk=walk, dur=7 + n % 4, delay=-n * 1.3)
                body.append(svg_bot); kfs.append(kf)
                if st == "error":
                    body.append(f'<g class="bl"><rect x="{x+14}" y="{floor_y-52}" width="4" height="10" fill="{RED}"/>'
                                f'<rect x="{x+14}" y="{floor_y-40}" width="4" height="4" fill="{RED}"/></g>')
                n += 1
    # エレベーター：右の縦の通路を 1 ドットずつ上下する
    ex = bx + bw + 12
    body.append(f'<rect x="{ex}" y="{top-4}" width="56" height="{fh*3+8}" fill="{INK}"/>'
                f'<rect x="{ex+4}" y="{top}" width="48" height="{fh*3}" fill="{LIGHT}"/>')
    stops = [top + 4 + i * fh for i in range(3)]
    kfs.append("@keyframes ev{0%,15%{transform:translateY(" + f"{stops[2]}px)}}" +
               f"33%,48%{{transform:translateY({stops[1]}px)}}66%,81%{{transform:translateY({stops[0]}px)}}"
               f"100%{{transform:translateY({stops[2]}px)}}}}")
    body.append(f'<g style="animation:ev 12s steps(30) infinite"><rect x="{ex+8}" y="0" width="40" height="{fh-8}" '
                f'fill="#fff" stroke="{INK}" stroke-width="4"/>{bot(ex + 12, fh - 44, ag["claude"]["color"])[0]}</g>')
    return svg(H, "".join(body), "".join(kfs), f"AIカンパニーの社員が働く様子（{info}）", bg=SKY[ctx["period"]])


def check():
    base = {"now": datetime(2026, 12, 20, 12, tzinfo=ZoneInfo("Asia/Tokyo")), "temp": 8.0, "events": None,
            "states": {"claude": "working", "codex": "error", "sonnet": "idle"}}
    for period in SKY:
        for kind in ("晴れ", "くもり", "雨", "雪", "不明"):
            for ev in (None, 0, 1, 5):
                c = dict(base, period=period, weather=kind, events=ev)
                for s in (header(c), company(c)):
                    assert s.endswith("</svg>") and s.count("<svg") == s.count("</svg>") and "None" not in s and "NaN" not in s, (period, kind, ev)
    night = company(dict(base, period="夜", weather="晴れ"))
    assert 'fill="#d97757"' in night and night.count("translate(") > 0  # 作業中の所長は夜も残る
    print("check ok")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check(); sys.exit()
    ctx = context()
    for name, f in (("header.svg", header), ("company.svg", company)):
        (ROOT / "assets" / name).write_text(f(ctx))
    print(ctx["now"], ctx["period"], ctx["weather"], ctx["temp"], ctx["events"], len(ctx["states"]), "states")

"""プロフィール README のドット絵の SVG（動く）を作る。GitHub Actions が 1 時間ごとに実行する。
使い方：python3 tools/make_header.py           → assets/header.svg（名前と路線図）、assets/company.svg（AI カンパニー）
        python3 tools/make_header.py --check   → 時間帯・天気・状態の組み合わせで作れるかを確かめる（書き出さない）
        python3 tools/make_header.py --sync    → 旧カンパニーの間取り・持ち場・社員の色を写す（PC で実行）
連動するもの：
  時刻（日本時間）      … 空の色、太陽と月、夜は作業中でない社員が帰る
  天気（調布、Open-Meteo）… 雨・雪・雲、気温
  社員の状態（公開中の研究所の API）… 旧カンパニーの間取りの持ち場で、作業中の社員だけが歩く。エラーは赤い「!」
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


def period_of(h):
    return "夜" if h < 5 or h >= 19 else "朝" if h < 10 else "昼" if h < 16 else "夕"


def context():
    now = datetime.now(ZoneInfo("Asia/Tokyo"))
    if os.environ.get("PROFILE_NOW"):
        now = datetime.fromisoformat(os.environ["PROFILE_NOW"]).replace(tzinfo=ZoneInfo("Asia/Tokyo"))
    h = now.hour
    period = period_of(h)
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


# ---------- AI カンパニー（旧カンパニーの間取り） ----------
# 間取りと持ち場は ~/ai-company/lab/layout.json の写し（assets/layout.json）。--sync で取り直す。
SHORT = {"データ分析・可視化室": "分析・可視化", "VLM 読み取り実験室": "VLM実験", "カフェテリア・購買": "カフェ",
         "仮眠・充電室": "充電", "アクティブプレイルーム": "プレイ", "リラックスルーム": "休む",
         "ボードゲームラウンジ": "ボドゲ", "ゲームラウンジ": "ゲーム", "福利厚生の廊下": "廊下", "食堂への通路": "通路",
         "エントランスホール": "ホール", "前庭（正面の入口）": "前庭", "中央アトリウム": "アトリウム", "受付・ロビー": "受付"}
STAFF = {"guard", "cleaner"}  # 夜も残り、常に巡回する
PATROL = {"cleaner": [(1.2, 29.2), (14.8, 29.2)], "guard": [(5.0, 24.8), (5.0, 27.0)]}  # 巡回の 2 点 [x, z]（m）
STATE_JA = {"working": ("作業中", "#2E8B57"), "running": ("作業中", "#2E8B57"), "idle": ("待機", GRAY),
            "error": ("エラー", RED), "quota_wait": ("上限待ち", "#B8860B"), "manual_only": ("手動のみ", GRAY),
            "not_configured": ("未接続", GRAY), "away": ("離席", GRAY), "break": ("休憩", GRAY)}


def sync():
    """旧カンパニーの間取り・持ち場と社員の色を、公開してよい項目だけ写す（PC で実行）。"""
    lay = json.loads((Path.home() / "ai-company/lab/layout.json").read_text())
    rooms = [{k: r.get(k) for k in ("id", "name", "x", "z", "w", "d", "accent", "outdoor")} |
             {"doors": [{k: d[k] for k in ("side", "at", "w")} for d in r.get("doors", [])]} for r in lay["rooms"]]
    st = {k: {"idle": v["idle"][:2], "st": [x["at"][:2] for x in v.get("st", [])]}
          for k, v in lay["stations"].items() if k != "note"}
    (ROOT / "assets/layout.json").write_text(json.dumps({"size": lay["size"], "rooms": rooms, "stations": st},
                                                        ensure_ascii=False, indent=1))
    ag = json.loads((Path.home() / "ai-company/agents.json").read_text())["agents"]
    keep = [a for a in ag if a["id"] in st]
    (ROOT / "assets/agents.json").write_text(json.dumps([{k: a[k] for k in ("id", "name", "color")} for a in keep],
                                                        ensure_ascii=False, indent=1))
    print("synced", len(rooms), "rooms", len(keep), "agents")


def tint(hexc, t):
    """色を白に t の割合で寄せる（床の色を淡くする）。"""
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02X%02X%02X" % tuple(round(c + (255 - c) * t) for c in (r, g, b))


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
    lay = json.loads((ROOT / "assets/layout.json").read_text())
    ag = {a["id"]: a for a in json.loads((ROOT / "assets/agents.json").read_text())}
    night, states = ctx["period"] == "夜", ctx["states"]
    S, ox, oy, wall = 20, 24, 24, 4  # 1 m＝20 px。x を右、z（奥→手前）を下に描く
    px = lambda v: round(v * S / 2) * 2   # 2 px の格子にそろえてドットらしくする
    pw, ph = px(lay["size"]["w"]), px(lay["size"]["d"])
    H = oy + ph + 24
    body, kfs = [], []
    wl, wk = weather_layer(ctx["weather"], night, W, H)
    body.append(wl); kfs.append(wk)
    # 床
    for r in lay["rooms"]:
        x, y, w, h = ox + px(r["x"]), oy + px(r["z"]), px(r["w"]), px(r["d"])
        fill = ("#4E6B4A" if night else "#CFE3B0") if r.get("outdoor") else tint(r["accent"] or "#EEEEEE", 0.62)
        body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')
    # 壁（扉の幅だけ開ける）
    for r in lay["rooms"]:
        if r.get("outdoor"):
            continue
        x0, z0, x1, z1 = r["x"], r["z"], r["x"] + r["w"], r["z"] + r["d"]
        for side, (a0, a1, fixed, horiz) in {"n": (x0, x1, z0, True), "s": (x0, x1, z1, True),
                                             "w": (z0, z1, x0, False), "e": (z0, z1, x1, False)}.items():
            gaps = sorted((a0 + d["at"] - d["w"] / 2, a0 + d["at"] + d["w"] / 2) for d in r["doors"] if d["side"] == side)
            cur = a0
            for g0, g1 in gaps + [(a1, a1)]:
                if g0 > cur:
                    if horiz:
                        body.append(f'<rect x="{ox+px(cur)}" y="{oy+px(fixed)-wall//2}" width="{px(g0)-px(cur)}" height="{wall}" fill="{INK}"/>')
                    else:
                        body.append(f'<rect x="{ox+px(fixed)-wall//2}" y="{oy+px(cur)}" width="{wall}" height="{px(g0)-px(cur)}" fill="{INK}"/>')
                cur = max(cur, g1)
    # 部屋の名前と設備
    for r in lay["rooms"]:
        x, y, w, h = ox + px(r["x"]), oy + px(r["z"]), px(r["w"]), px(r["d"])
        name = SHORT.get(r["name"], r["name"])
        t, tw = text(name, x + 6, y + 5, 1, "#FFFFFF" if night and r.get("outdoor") else GRAY)
        if tw <= w - 10:
            body.append(t)
        if r["id"] == "srv":  # 計算機室のラックの表示灯が点滅する
            for k in range(3):
                rx = x + 14 + k * 40
                body.append(f'<rect x="{rx}" y="{y+40}" width="24" height="{h-60}" fill="#55627A"/>')
                for j in range(5):
                    c = ["#33b8d6", "#86A88B", YEL][(j + k) % 3]
                    body.append(f'<rect class="bl" x="{rx+5+(j%2)*8}" y="{y+48+j*14}" width="6" height="4" fill="{c}" '
                                f'style="animation-delay:{(j+k)%5*0.2:.1f}s"/>')
        if r["id"] == "atr":  # アトリウムの木
            cx, cy = x + w // 2, y + h // 2
            body.append(f'<rect x="{cx-18}" y="{cy-18}" width="36" height="36" fill="#86A88B"/>'
                        f'<rect x="{cx-10}" y="{cy-26}" width="20" height="52" fill="#86A88B"/>'
                        f'<rect x="{cx-26}" y="{cy-10}" width="52" height="20" fill="#86A88B"/>'
                        f'<rect x="{cx-4}" y="{cy-4}" width="8" height="8" fill="#6B5B45"/>')
    # 社員：持ち場に立つ。作業中は待機の位置と作業の位置を行き来する
    bs = 3  # ロボット 1 ドット＝3 px（24×24 px）
    for i, (aid, a) in enumerate(ag.items()):
        st = lay["stations"].get(aid)
        if not st:
            continue
        active = states.get(aid) in ACTIVE or aid in STAFF
        if night and not active and states.get(aid) != "error":
            continue  # 夜は作業中でない社員が帰る（エラーで止まった社員は残る）
        pts = PATROL.get(aid) or [st["idle"]] + [p for p in st["st"] if p != st["idle"]]
        xy = [(ox + px(p[0]) - 12, oy + px(p[1]) - 18) for p in pts]
        legs = sprite(BOT + LEGS[0], 0, 0, bs, a["color"], "f1") + sprite(BOT + LEGS[1], 0, 0, bs, a["color"], "f2")
        still = sprite(BOT + LEGS[0], 0, 0, bs, a["color"])
        if active and len(xy) > 1:
            name = f"m_{aid}"
            n = len(xy)
            frames = "".join(f"{round(100*k/n)}%,{round(100*k/n+100/n/2)}%{{transform:translate({x}px,{y}px)}}"
                             for k, (x, y) in enumerate(xy))
            kfs.append(f"@keyframes {name}{{{frames}100%{{transform:translate({xy[0][0]}px,{xy[0][1]}px)}}}}")
            body.append(f'<g style="animation:{name} {6+n*2}s steps(16) {-i*1.7:.1f}s infinite">{legs}</g>')
        else:
            body.append(f'<g transform="translate({xy[0][0]} {xy[0][1]})">{still if not active else legs}</g>')
        if states.get(aid) == "error":
            x, y = xy[0]
            body.append(f'<g class="bl"><rect x="{x+10}" y="{y-16}" width="4" height="10" fill="{RED}"/>'
                        f'<rect x="{x+10}" y="{y-4}" width="4" height="4" fill="{RED}"/></g>')
    # 右の欄：題名・日時と天気・社員の状態
    fg = "#FFFFFF" if night else NAVY
    sub = "#E2E6E8" if night else GRAY
    rx = ox + pw + 28
    body.append(text("AIカンパニー", rx, oy, 2, fg)[0])
    temp = f" {ctx['temp']:.0f}°C" if ctx["temp"] is not None else ""
    info = f"{ctx['now']:%m/%d %H:%M} 調布 {ctx['weather']}{temp}"
    body.append(text(f"{ctx['now']:%m/%d %H:%M}", rx, oy + 44, 1, sub)[0])
    body.append(text(f"調布 {ctx['weather']}{temp}", rx, oy + 64, 1, sub)[0])
    if ctx["weather"] == "晴れ":  # 太陽と月は晴れの時だけ
        body.append(sprite(MOON, W - 56, oy + 44, 4, "#F2E6A0") if night else sprite(SUN, W - 60, oy + 40, 4, "#F2B630"))
    y = oy + 110
    body.append(text("社員", rx, y, 1, fg)[0])
    for aid, a in ag.items():
        y += 30
        body.append(sprite(BOT + LEGS[0], rx, y, 2, a["color"]))
        body.append(text(a["name"], rx + 24, y, 1, fg)[0])
        label, col = ("巡回中", "#2E8B57") if aid in STAFF else STATE_JA.get(states.get(aid), ("—", sub))
        if night:  # 夜空の上でも読める明るさにする
            col = {GRAY: sub, "#2E8B57": "#7FD19B", RED: "#FF8A8A"}.get(col, col)
        body.append(text(label, rx + 120, y, 1, col)[0])
    return svg(H, "".join(body), "".join(kfs), f"AIカンパニーの間取りと社員の様子（{info}）", bg=SKY[ctx["period"]])


def check():
    assert [period_of(h) for h in range(24)] == ["夜"] * 5 + ["朝"] * 5 + ["昼"] * 6 + ["夕"] * 3 + ["夜"] * 5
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
    if "--sync" in sys.argv:
        sync(); sys.exit()
    ctx = context()
    for name, f in (("header.svg", header), ("company.svg", company)):
        (ROOT / "assets" / name).write_text(f(ctx))
    print(ctx["now"], ctx["period"], ctx["weather"], ctx["temp"], ctx["events"], len(ctx["states"]), "states")

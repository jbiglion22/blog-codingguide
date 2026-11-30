# 「삼성 휴머노이드 vs 아틀라스」 클립 영상(소리 없음, 1080×1920)을 만든다. 더빙·음악은 사용자가 앱에서 넣는다.
# 화면 글자는 짧게(장면당 큰 글 한 줄 + 짧은 한 줄), 설명은 더빙으로 한다(사용자 지시, 2026-11-30).
# 실행:
#   python 도구/클립합성_삼성아틀라스.py            → clip/삼성아틀라스-클립.mp4 + 낭독대본.md + 미리보기
#   python 도구/클립합성_삼성아틀라스.py preview    → 미리보기(clip/미리보기/contact.png)와 낭독대본.md만
#   python 도구/클립합성_삼성아틀라스.py 출력.mp4    → 시험용 출력 경로
# 배경 그림은 clip/배경/에 있으면 쓰고(이미지요청-클립.md), 없으면 임시 배경을 쓴다.
import os, sys, math, re, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POST = os.path.join(ROOT, "문서", "네이버-코딩가이드", "20261130_삼성-아틀라스-휴머노이드")
IMG = os.path.join(POST, "images"); CLIP = os.path.join(POST, "clip"); BGD = os.path.join(CLIP, "배경")
FFMPEG = "C:/ffmpeg/bin/ffmpeg.exe"; FONT = "C:/Windows/Fonts/NotoSansKR-VF.ttf"
W, H, FPS, FADE = 1080, 1920, 24, 0.3
WHITE = (255, 255, 255); S_C = (98, 110, 230); A_C = (240, 120, 40); OK = (40, 160, 110); NEWS = (230, 170, 40)
READ = 5.5  # 더빙 1초에 읽는 글자 수(공백 제외)

SCENES = [
 dict(key="01-표지", bg="01-표지.png", bgcap=True, big=["삼성이 로봇을", "만든다?"], label="상대는 현대차그룹 아틀라스",
      say="삼성이 사람처럼 생긴 로봇을 만들고 있습니다. 상대는 현대차그룹의 아틀라스. 둘은 무엇이 다를까요?"),
 dict(key="02-손", img=("03-로봇-손-장면.png", None), cap="상상 장면 · 실제 제품 아님", big=["승부처는 '손'"],
      small=("삼성: 손가락 관절마다 구동부", "news"),
      say="공장 로봇의 승부처는 손입니다. 보도에 따르면 삼성은 손가락 관절마다 구동부를 달아, 손안에서 물건을 돌리고 고쳐 쥘 수 있게 했습니다. 폴더블폰 힌지 기술도 썼다고 합니다."),
 dict(key="03-아틀라스-손", img=("04-아틀라스-손-자유도.png", (0, 280, 1080, 1262)), cap="동그라미는 실제 관절 위치 아님",
      big=["자유도 {n}"], count=13, small=("아틀라스 새 손 · 손가락 4개", "ok"),
      say="아틀라스의 새 손은 손가락이 네 개입니다. 새끼손가락을 뺐습니다. 대신 자유도는 십삼, 손끝과 손바닥으로 누르는 힘도 느낍니다."),
 dict(key="04-배터리", bg="04-배터리.png", bgcap=True, big=["{n}분"], count=3, bigsize=230, label="배터리를 스스로 갈아 끼우는 시간",
      small=("아틀라스 · 키 1.9m · 무게 90kg", "ok"),
      say="아틀라스는 키 일 점 구 미터, 무게 구십 킬로그램. 순간 오십 킬로그램까지 들고, 배터리는 삼 분 안에 스스로 갈아 끼웁니다."),
 dict(key="05-두발-바퀴", img=("05-두발-바퀴-장면.png", None), cap="상상 장면 · 실제 제품 아님", big=["두 발? 바퀴?"],
      small=("삼성은 아직 미공개", "news"),
      say="아틀라스는 두 발로 걷습니다. 삼성 로봇이 두 발일지 바퀴일지는 아직 공개되지 않았고, 업계는 두 발을 예상합니다."),
 dict(key="06-공장", bg="06-공장.png", bgcap=True, big=["{n}대"], count=25000, bigsize=190, label="아틀라스 첫 배치 계획",
      small=("2026년 9월부터 공장에서 훈련 중", "ok"),
      say="아틀라스는 이미 미국 현대차그룹 공장 안 훈련 센터에서 일을 배우고 있습니다. 앞으로 몇 년간 현대차와 기아 공장에 이만오천 대부터 배치할 계획입니다."),
 dict(key="07-CES", bg="07-무대.png", big=["2027년 1월", "CES"], label="삼성 로봇 첫 공개 예정",
      small=("2026년 11월 기준 · 삼성 정보는 보도", None),
      say="삼성 로봇은 이천이십칠년 일월 씨이에스에서 처음 공개될 예정입니다. 손가락은 몇 개인지, 두 발인지, 스스로 움직이는지 지켜보세요. 삼성 정보는 보도 기준이라 바뀔 수 있습니다."),
]
for s in SCENES:
    s["dur"] = math.ceil(len(re.sub(r"\s", "", s["say"])) / READ + 1.2)


def F(n, w="Bold"):
    f = ImageFont.truetype(FONT, n); f.set_variation_by_name(w); return f


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def cover(img, zoom):
    r = max(W / img.width, H / img.height) * zoom
    im = img.resize((round(img.width * r), round(img.height * r)), Image.BILINEAR)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


_cache = {}
def layers(s):
    """장면의 바탕(움직이는 부분)과 가운데 그림을 준비한다."""
    if s["key"] in _cache: return _cache[s["key"]]
    full = center = None
    if s.get("bg"):
        p = os.path.join(BGD, s["bg"])
        if os.path.exists(p): full = Image.open(p).convert("RGB")
    if s.get("img"):
        name, crop = s["img"]; c = Image.open(os.path.join(IMG, name)).convert("RGB")
        if crop: c = c.crop(crop)
        full = cover(c, 1.0).filter(ImageFilter.GaussianBlur(40))
        full = Image.blend(full, Image.new("RGB", (W, H), (10, 12, 22)), 0.55)
        cw = 980 if c.height / c.width < 0.75 else 780; center = c.resize((cw, round(c.height * cw / c.width)), Image.LANCZOS)
    if full is None:  # 배경을 받기 전 임시 배경
        full = Image.new("RGB", (W, H), (16, 20, 40)); d = ImageDraw.Draw(full)
        for y in range(H): d.line([(0, y), (W, y)], fill=(16 + y // 60, 20 + y // 70, 40 + y // 40))
    shade = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(shade)
    for y in range(H):  # 글자 자리(위·아래)를 어둡게
        a = 0
        if y < 900: a = 200 * min(1, max(0, (900 - y) / 500))
        if y > 1250: a = max(a, 210 * min(1, (y - 1250) / 250))
        sd.line([(0, y), (W, y)], fill=int(a))
    _cache[s["key"]] = (full, center, shade)
    return _cache[s["key"]]


def text_c(d, y, t, f, fill, alpha=1.0, shadow=True):
    x = (W - d.textlength(t, font=f)) / 2
    if shadow: d.text((x + 3, y + 4), t, font=f, fill=(0, 0, 0, int(160 * alpha)))
    d.text((x, y), t, font=f, fill=fill + (int(255 * alpha),))


def fmt(n): return f"{n:,}"


def frame(s, t):
    full, center, shade = layers(s)
    z = 1.0 + 0.06 * (t / s["dur"])
    base = cover(full, z) if not center else full.copy()
    base = Image.composite(Image.new("RGB", (W, H), (6, 8, 16)), base, shade)
    if center is not None:
        zz = 1.0 + 0.05 * (t / s["dur"]); c = center.resize((round(center.width * zz), round(center.height * zz)), Image.BILINEAR)
        top = 640 if center.height < 800 else 560
        m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, c.width - 1, c.height - 1], radius=30, fill=255)
        base.paste(c, ((W - c.width) // 2, top - (c.height - center.height) // 2), m)
        cap_y = top + center.height + 18
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # 위 배지(항상)
    f = F(34); tag = "삼성 vs 아틀라스 휴머노이드"; tw = d.textlength(tag, font=f)
    d.rounded_rectangle([60, 240, 60 + tw + 48, 302], radius=31, fill=(240, 120, 40, 235)); d.text((84, 248), tag, font=f, fill=WHITE)
    # 큰 글자: 0.25초부터 아래에서 올라오며 나타남
    a = ease((t - 0.25) / 0.45); dy = int(40 * (1 - a))
    n = s.get("count")
    val = None
    if n: val = round(n * ease((t - 0.35) / 1.1)) if n > 20 else max(0, min(n, int(n * ease((t - 0.35) / 1.1) + 0.999)))
    size = s.get("bigsize", 116 if len(s["big"]) > 1 else 124)
    y = 350 if len(s["big"]) > 1 else 380
    for i, line in enumerate(s["big"]):
        line = line.replace("{n}", fmt(val) if n else "")
        text_c(d, y + dy + i * int(size * 1.18), line, F(size, "Black"), WHITE, a)
    ly = y + len(s["big"]) * int(size * 1.18) + 16
    if s.get("label"):
        a2 = ease((t - 0.7) / 0.4); text_c(d, ly, s["label"], F(52, "Medium"), (235, 236, 244), a2)
    if center is not None and s.get("cap"):
        text_c(d, cap_y, s["cap"], F(34, "Regular"), (200, 202, 212), a, shadow=False)
    if s.get("small"):
        txt, kind = s["small"]; a3 = ease((t - 1.1) / 0.4); ft = F(46)
        bw = 0; fb = F(32)
        if kind:
            bt = {"ok": "공식", "news": "보도"}[kind]; bw = d.textlength(bt, font=fb) + 36 + 18
        total = d.textlength(txt, font=ft) + bw; x = (W - total) / 2; yy = 1420
        if kind:
            col = OK if kind == "ok" else NEWS
            d.rounded_rectangle([x, yy + 6, x + bw - 18, yy + 58], radius=26, fill=col + (int(255 * a3),))
            d.text((x + 18, yy + 10), bt, font=fb, fill=WHITE + (int(255 * a3),))
        d.text((x + bw + 2, yy + 4), txt, font=ft, fill=(0, 0, 0, int(150 * a3)))
        d.text((x + bw, yy), txt, font=ft, fill=WHITE + (int(255 * a3),))
    if s.get("bgcap"):
        text_c(d, 1492, "그림은 상상 장면 · 실제 제품 아님", F(32, "Regular"), (205, 207, 216), ease((t - 1.1) / 0.4), shadow=False)
    base = base.convert("RGBA"); base.alpha_composite(ov)
    return base.convert("RGB")


def write_script():
    rows, t = [], 0
    for i, s in enumerate(SCENES, 1):
        n = len(re.sub(r"\s", "", s["say"]))
        rows.append(f"| {i} {s['key'][3:]} | {t // 60}:{t % 60:02d}~{(t + s['dur']) // 60}:{(t + s['dur']) % 60:02d} | {s['dur']}초 | {s['say']} | {n} |")
        t += s["dur"]
    txt = (f"# 낭독대본 — 삼성 휴머노이드 vs 아틀라스 (클립 {t // 60}분 {t % 60}초)\n\n"
           "- 영상에는 소리가 없습니다. 아래 \"읽을 글\"을 장면마다 더빙하고, 음악은 따로 넣어 주세요.\n"
           "- 화면 글자는 짧게 두고 설명은 더빙이 맡습니다. 숫자는 읽는 말로 풀어 적었습니다.\n"
           f"- 장면 길이는 1초에 {READ}글자(공백 제외)로 읽는 속도에 맞췄습니다. 더빙이 길면 말 속도를 조금 올려 주세요.\n"
           "- 앱의 자막 기능은 화면 글자와 겹치니 쓰지 않는 것을 권합니다.\n"
           "- 이 파일은 `도구/클립합성_삼성아틀라스.py`가 만듭니다(직접 고치지 말고 스크립트의 say를 고친 뒤 다시 실행).\n\n"
           "| 장면 | 시작~끝 | 길이 | 읽을 글 | 글자 수 |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
    open(os.path.join(CLIP, "낭독대본.md"), "w", encoding="utf-8").write(txt)
    return t


def preview():
    os.makedirs(os.path.join(CLIP, "미리보기"), exist_ok=True)
    tw, th = 300, 533; sheet = Image.new("RGB", (tw * 4 + 50, th * 2 + 30), (50, 50, 50))
    for i, s in enumerate(SCENES):
        im = frame(s, s["dur"] - 0.5); sheet.paste(im.resize((tw, th), Image.LANCZOS), (10 + (i % 4) * (tw + 10), 10 + (i // 4) * (th + 10)))
        if i == 0: im.save(os.path.join(CLIP, "미리보기", "01-표지-큰화면.png"))
    sheet.save(os.path.join(CLIP, "미리보기", "contact.png"))


if __name__ == "__main__":
    total = write_script(); preview()
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        print("미리보기·낭독대본 완료", total, "초"); sys.exit()
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(CLIP, "삼성아틀라스-클립.mp4")
    p = subprocess.Popen([FFMPEG, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i, s in enumerate(SCENES):
        nf = s["dur"] * FPS; nxt = frame(SCENES[i + 1], 0) if i + 1 < len(SCENES) else None
        for k in range(nf):
            t = k / FPS; im = frame(s, t)
            if nxt is not None and t > s["dur"] - FADE:
                im = Image.blend(im, nxt, (t - (s["dur"] - FADE)) / FADE)
            p.stdin.write(im.tobytes())
        print(s["key"], s["dur"], "초")
    p.stdin.close(); p.wait()
    print("완료:", out, total, "초")

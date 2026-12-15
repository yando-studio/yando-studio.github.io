#!/usr/bin/env python3
"""Build the 자람 한자 (Hanjatory) landing page and its web demo page (Korean only).

    python3 tools/build_hanjatory_pages.py

Writes hanjatory/index.html and hanjatory/demo/index.html from one file.
Edit the copy below and re-run; do not edit the generated HTML by hand.

Layout and styles come from build_cashtory_pages.py with 자람 한자's colors swapped
in (same way as build_shelftory_pages.py), so every product page stays alike.
Copy follows the Play listing in the app repo (C:\\Appcreate\\Hanjatory, docs/스토어등록.md)
so the page claims only what ships. Korea only, so there is no English page.

Before launch PLAY is None: every Google Play button becomes a "출시 예정" badge.
On launch, set PLAY to the store URL and re-run.

Screenshots: hanjatory/assets/screens/ are the caption-free store screenshots
(store/phone-raw, store/tablet-raw in the app repo) resized to webp.
Web demo: hanjatory/demo/app/ is `npm run web-demo` output from the app repo (web-demo/README.md).
"""
from html import escape
from pathlib import Path

from build_cashtory_pages import CSS as CASHTORY_CSS, webp_size

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://yandostudio.co.kr"
PLAY = "https://play.google.com/store/apps/details?id=com.yandostudio.hanjatory"  # 2026-12-15 출시
PRIVACY = "https://yandostudio.co.kr/hanjatory-privacy/"
MAIL = "mailto:official.yo.studio@gmail.com"
PATH = "/hanjatory/"
DEMO = "/hanjatory/demo/"
OG_VERSION = "20261121"
# Bump when the screenshots are replaced, so browsers fetch the new images
SHOTS_VER = "20261203"

# CashTory purple → 자람 한자's brand (the 2026-11-20 icon and store art):
# notebook-grid paper, navy ink, the app's default blue as the point colour, sprout green.
PAPER, NAVY, BLUE, SPROUT = "#FAF9F5", "#1B2450", "#2C66C4", "#7CC242"
COLORS = [
    ("--accent:#6750C7;--accent-soft:#ECE9F7;--point:#6750C7;--point-soft:#ECE9F7",
     f"--accent:{NAVY};--accent-soft:#E8EBF5;--point:{BLUE};--point-soft:#E6EEFA"),
    ("#F6F7FB", "#F7F6F1"), ("#E4E5EC", "#E2E3EE"),
    ("rgba(246,247,251,.88)", "rgba(247,246,241,.88)"), ("rgba(228,229,236,.8)", "rgba(226,227,238,.8)"),
    ("rgba(103,80,199,.22)", "rgba(27,36,80,.22)"), ("rgba(28,17,71,.16)", "rgba(27,36,80,.16)"),
    ("rgba(36,28,75,.09)", "rgba(27,36,80,.08)"), ("rgba(31,25,62,.22)", "rgba(27,36,80,.2)"),
    ("#DDD7FF 0,#EFEAFF 48%,rgba(239,234,255,0) 72%", "#DCE5F7 0,#ECF1FA 48%,rgba(236,241,250,0) 72%"),
    ("linear-gradient(180deg,#F0EDFB,#F7F6FC)", f"linear-gradient(180deg,#EEF1F9,{PAPER})"),
    ("linear-gradient(135deg,#6750C7,#4B36A8)", f"linear-gradient(135deg,{NAVY},#2A3878)"),
    ("#E2DCFF", "#D5DDF2"), ("#5547a1", "#2A3878"),
    (".tryBand .pill{background:#fff;color:var(--accent);", f".tryBand .pill{{background:{SPROUT};color:{NAVY};"),
]
CSS = CASHTORY_CSS
for a, b in COLORS:
    assert a in CSS, a
    CSS = CSS.replace(a, b)

# The hero gets the notebook grid from the store art.
EXTRA_CSS = f"""
.hero{{background-color:{PAPER};background-image:linear-gradient(#E4E5F6 1px,transparent 1px),linear-gradient(90deg,#E4E5F6 1px,transparent 1px);background-size:48px 48px}}
.listItem span.check{{margin-top:2px}}
.textCard{{background:#fff;border:1px solid var(--line);border-radius:24px;padding:26px;box-shadow:var(--shadow);width:min(420px,100%)}}
.textCard .list{{margin-top:0}}
.phone.flat{{transform:none}}
.shot.wide{{width:min(560px,100%)}}
.soon{{cursor:default;opacity:.9}}
.soon::before{{content:"";width:8px;height:8px;margin-right:8px;border-radius:50%;background:{SPROUT}}}
"""

C = {
    "title": "자람 한자 — 어린이부터 어른까지, 한자 공부는 자람 하나로",
    "desc": "처음 배우는 한자부터 급수 시험, 사자소학 · 명심보감 같은 고전까지. 매일 조금씩 배우고, 알맞은 날에 복습하고, 배운 만큼 자람 나무가 자라는 한자 공부 앱.",
    "nav": [("#routine", "오늘 학습"), ("#tree", "자람 나무"), ("#classic", "고전"), ("#family", "가족"), (DEMO, "체험하기")],
    "hero_h1": "첫 한자부터<br>명심보감까지.",
    "hero_lead": "매일 조금씩 배우고, 알맞은 날에 다시 떠올리고, 배운 만큼 나무가 자라요. 어린이부터 어른까지 온 가족이 한 기기에서 함께 공부하는 한자 앱이에요.",
    "hero_demo": "설치 없이 체험하기",
    "hero_micro": "무료 · 회원가입 없이 바로 시작 · Android",
    "float1": ("배운 한자는", "나무에 열매로"),
    "float2": ("1일 · 3일 · 7일 …", "알맞은 날에 복습"),
    "alt_home": "자람 한자 오늘 화면 — 오늘 학습 세 걸음",
    "trust": [("회원가입 없이", "설치하고 바로 시작해요."),
              ("기록은 이 기기에만", "공부 기록을 서버로 보내지 않아요."),
              ("어린이 프로필은 광고 없음", "공부 화면에도 광고가 없어요."),
              ("획순 6,300자 이상", "한 획씩 보고 따라 써요.")],
    "sections": [
        {"id": "routine", "k": "TODAY", "h": "매일 짧게,<br>오늘 학습 세 걸음.",
         "p": "오늘 학습은 복습 → 새 한자 → 잊기 전에 한 번 더, 세 걸음이 한눈에 보여요. 새 한자는 한자 카드 → 따라 쓰기 → 교과 낱말 → 퀴즈로 익히고, 한 번 더에서 오늘 배운 글자를 낱말 문제와 짝 맞추기로 다시 떠올려요. 끝내면 출석 도장을 꾹 찍어요.",
         "list": [("세 걸음", "복습 → 새 한자 → 한 번 더"),
                  ("한자 카드 · 따라 쓰기", "훈음 · 획순 · 짝 글자까지"),
                  ("출석 도장", "오늘 한 일과 이번 주 도장")],
         "img": ("/hanjatory/assets/screens/card.webp", "한자 카드 화면"), "frame": "phone"},
        {"id": "tree", "k": "JARAM TREE", "h": "배운 만큼 자라는<br>자람 나무.",
         "p": "한자 하나를 배우면 나무에 열매가 하나 열려요. 복습할 때가 된 열매는 물이 필요하다고 알려 주고, 100자를 채우면 나무가 다 자라 나만의 숲이 생겨요. 어린이 · 학생 · 급수 준비 · 취미마다 나무 모양이 달라요.",
         "img": ("/hanjatory/assets/screens/tree.webp", "한자 열매가 열린 자람 나무"), "frame": "phone"},
        {"id": "review", "k": "REVIEW", "h": "잊지 않게,<br>알맞은 날에 다시.",
         "p": "배운 한자는 1일 · 3일 · 7일 · 14일 · 30일 … 알맞은 날에 다시 나와요. 틀린 한자는 다음 날 다시, 익은 한자는 낱말 문제로 다시 만나요. 하루 복습 양은 늘 같아서 며칠 쉬어도 부담 없고, 더 하고 싶을 때만 더 복습해요.",
         "list": [("간격 반복 복습", "틀리면 내일, 맞히면 더 멀리"),
                  ("다시 보는 한자", "예전에 배운 글자를 하루 한 번"),
                  ("오답 노트", "헷갈리는 한자만 모아서")],
         "img": ("/hanjatory/assets/screens/quiz.webp", "한자 퀴즈 화면"), "frame": "phone"},
        {"id": "write", "k": "STROKE ORDER", "h": "획순을 한 획씩,<br>손가락으로 따라 쓰기.",
         "p": "6,300자가 넘는 한자의 획순을 한 획씩 보여 줘요. 연한 글자 위에 손가락으로 따라 써 보며 익히고, 모르는 한자는 손글씨로 그려서 찾을 수도 있어요.",
         "img": ("/hanjatory/assets/screens/write.webp", "따라 쓰기 화면"), "frame": "phone"},
        {"id": "exam", "k": "EXAM · SCHOOL", "h": "급수 시험도,<br>교과서 속 낱말도.",
         "p": "8급부터 특급까지 급수별 코스로 한자 급수 시험을 준비하고, 실제 시험 형식의 모의고사로 마무리해요. 초 · 중 · 고 교과서에 나오는 한자어로 낱말을 넓히고, 오늘의 사자성어는 내가 배운 한자가 든 성어부터 보여 줘요.",
         "list": [("급수 코스", "8급부터 특급까지"),
                  ("급수 모의고사", "실제 시험과 같은 문항 수 · 시간 · 합격선"),
                  ("교과 낱말", "초 · 중 · 고 교과서 속 한자어"),
                  ("사자성어 457개", "내가 배운 한자가 든 성어부터")]},
        {"id": "classic", "k": "CLASSICS", "h": "천자문부터<br>명심보감까지.",
         "p": "천자문 · 사자소학 · 동몽선습 · 명심보감 · 격몽요결 · 손자병법. 구절을 끊어 읽고, 글자를 누르면 뜻과 소리가 나와요. 풀이와 빈칸 퀴즈로 좋은 구절을 내 것으로 만들어요.",
         "img": ("/hanjatory/assets/screens/classic.webp", "명심보감 끊어 읽기 화면"), "frame": "phone"},
        {"id": "play", "k": "PRACTICE", "h": "공부가 지루할 땐<br>한자 놀이로.",
         "p": "연습 탭은 한자 익히기 · 낱말 익히기 · 놀이 세 갈래예요. 떠올리기 카드 · 한자 퀴즈 · 쓰기 연습으로 글자를 익히고, 뜻 짐작하기 · 낱말 가족 · 낱말 만들기로 낱말을 넓혀요. 놀이는 여섯 가지 — 짝 잇기 · 한자 꽃비 · 생선을 지켜라 · 한자 벽돌깨기 · 한자 비행기 · 한자 낱말퀴즈.",
         "list": [("한자 익히기", "카드 · 퀴즈 · 쓰기 · 모의고사"),
                  ("낱말 익히기", "뜻 짐작 · 낱말 가족 · 낱말 만들기"),
                  ("놀이 여섯 가지", "벽돌깨기 · 비행기 · 낱말퀴즈 …")],
         "img": ("/hanjatory/assets/screens/game.webp", "한자 벽돌깨기 놀이 화면"), "frame": "phone"},
        {"id": "family", "k": "FAMILY", "h": "한 기기에서<br>온 가족이 함께.",
         "p": "프로필을 여러 개 만들어 가족이 함께 써요. 어린이 · 학생 · 급수 준비 · 취미 — 학습자에 맞춰 화면과 분량이 달라지고, 공부 기록과 배지는 사람마다 따로 쌓여요.",
         "list": [("어린이", "쉬운 말과 큰 글자, 광고 없이"),
                  ("학생 · 급수 준비", "교과 낱말과 급수 코스"),
                  ("취미", "고전 구절과 사자성어를 천천히")],
         "img": ("/hanjatory/assets/screens/family.webp", "가족 프로필 화면"), "frame": "phone"},
        {"id": "tablet", "k": "TABLET", "h": "태블릿에서는<br>더 크게.",
         "p": "태블릿 화면에 맞춰 넓게 보여 주고, 가로로 돌려서도 쓸 수 있어요. 다크 모드와 테마 색 24가지 중에서 마음에 드는 색을 골라요.",
         "img": ("/hanjatory/assets/screens/tablet.webp", "태블릿 오늘 화면"), "frame": "wide"},
    ],
    "data_k": "SAFE & SIMPLE",
    "data_h": "아이에게도 안심하고 맡길 수 있게.",
    "data": [("✓", "어린이 프로필은 광고 없음", "어린이 프로필에서는 광고를 보여 주지도, 불러오지도 않아요. 다른 프로필에도 전체 이용가 광고만 나와요."),
             ("⌂", "기록은 이 기기에만", "회원가입도, 개발자 서버도 없어요. 프로필과 공부 기록은 기기 안에만 저장돼요."),
             ("↻", "백업 · 되살리기", "백업 파일을 직접 만들어 새 기기로 옮길 수 있어요."),
             ("♪", "원할 때만 알림", "매일 공부 알림은 켠 사람에게만, 기기 안에서 예약돼요.")],
    "try_h": "설치하기 전에,<br>먼저 눌러 보세요.",
    "try_p": "실제 앱을 브라우저에서 바로 써 볼 수 있어요. 처음 화면에서 학습자를 고르면 18일 동안 공부한 예시 기록으로 시작해요. 입력한 내용은 저장되지 않습니다.",
    "try_btn": "웹에서 체험하기",
    "final_h": "한 글자씩,<br>꾸준히 자라는 한자 공부.",
    "final_p": "무료로 이용할 수 있으며, 어린이 프로필을 뺀 화면에 앱 내 광고가 표시됩니다.",
    "final_play": "Google Play에서 다운로드",
    "soon": "곧 Google Play에서 만나요",
    "soon_short": "출시 예정",
    "note": "※ 각 한자 급수 시험 주관 기관과 관계없는 개인 학습용 앱이에요.",
    "footer": [("/", "Y&O STUDIO"), (PRIVACY, "개인정보처리방침"), (MAIL, "문의하기")],
}


def play_button(label: str, cls: str = "pill") -> str:
    """A Google Play link once the app is out; until then a badge that goes nowhere."""
    if PLAY:
        return f'<a class="{cls}" href="{PLAY}">{escape(label)}</a>'
    short = C["soon_short"] if "small" in cls else C["soon"]
    return f'<span class="{cls} ghost soon" aria-disabled="true">{escape(short)}</span>'


def head(title: str, desc: str, url: str, extra: str = "") -> str:
    e = escape
    return f"""  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1{extra}" />
  <meta name="theme-color" content="{NAVY}" />
  <meta name="description" content="{e(desc)}" />
  <link rel="canonical" href="{url}" />
  <link rel="icon" href="/hanjatory/assets/favicon-48.png" type="image/png" />
  <link rel="apple-touch-icon" href="/hanjatory/assets/apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Y&amp;O STUDIO" />
  <meta property="og:locale" content="ko_KR" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:image" content="{SITE}/hanjatory/assets/og-image.jpg?v={OG_VERSION}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <title>{e(title)}</title>"""


def page() -> str:
    e = escape

    def img(src, alt, eager=False):
        w, h = webp_size(ROOT / src.lstrip("/"))
        loading = "" if eager else ' loading="lazy" decoding="async"'
        return f'<img src="{src}?v={SHOTS_VER}" alt="{e(alt)}" width="{w}" height="{h}"{loading}>'

    def items(rows):
        return "".join(
            f'<div class="listItem"><span class="check">✓</span><div><b>{e(b)}</b><small>{e(s)}</small></div></div>'
            for b, s in rows
        )

    nav = "".join(f'<a href="{h}">{e(t)}</a>' for h, t in C["nav"])
    trust = "".join(f'<div class="trustItem"><b>{e(b)}</b><span>{e(s)}</span></div>' for b, s in C["trust"])

    sections = []
    for i, s in enumerate(C["sections"]):
        cls = "block" + (" tint" if i % 2 == 0 else "")
        rev = " rev" if i % 2 == 1 else ""
        lst = f'<div class="list">{items(s["list"])}</div>' if s.get("list") and s.get("img") else ""
        if s.get("img"):
            src, alt = s["img"]
            media = (f'<div class="phone flat">{img(src, alt)}</div>' if s["frame"] == "phone"
                     else f'<figure class="shot wide">{img(src, alt)}</figure>')
        else:
            media = f'<div class="textCard"><div class="list">{items(s["list"])}</div></div>'
        sections.append(f"""
    <section class="{cls}" id="{s['id']}">
      <div class="wrap split{rev}">
        <div>
          <p class="kicker">{s['k']}</p>
          <h2>{s['h']}</h2>
          <p class="sectionLead">{e(s['p'])}</p>{lst}
        </div>
        <div class="media">{media}</div>
      </div>
    </section>""")

    data = "".join(
        f'<div class="card dataCard"><i aria-hidden="true">{i}</i><div><b>{e(t)}</b><p>{e(p)}</p></div></div>'
        for i, t, p in C["data"]
    )
    footer = "".join(f'<a href="{h}">{e(t)}</a>' for h, t in C["footer"])

    return f"""<!doctype html>
<!-- Generated by tools/build_hanjatory_pages.py — edit that file, not this one. -->
<html lang="ko">
<head>
{head(C['title'], C['desc'], SITE + PATH)}
  <style>{CSS}{EXTRA_CSS}  </style>
</head>
<body>
  <header class="top">
    <div class="wrap nav">
      <a class="brand" href="{PATH}"><img src="/hanjatory/assets/app-icon.webp" alt="" width="36" height="36"><span>자람 한자</span></a>
      <div class="navRight">
        <nav class="navlinks" aria-label="자람 한자">{nav}</nav>
        {play_button("Google Play", "pill small")}
      </div>
    </div>
  </header>

  <main>
    <section class="hero">
      <div class="wrap heroGrid">
        <div>
          <div class="eyebrow">字 + 자라다 + 잘함</div>
          <h1>{C['hero_h1']}</h1>
          <p class="lead">{e(C['hero_lead'])}</p>
          <div class="cta">
            {play_button("Google Play에서 시작하기")}
            <a class="pill{' ghost' if PLAY else ''}" href="{DEMO}">{e(C['hero_demo'])}</a>
          </div>
          <div class="micro">{e(C['hero_micro'])}</div>
        </div>
        <div class="stage">
          <div class="halo"></div>
          <div class="phone">{img("/hanjatory/assets/screens/home.webp", C['alt_home'], eager=True)}</div>
          <div class="float one">{e(C['float1'][0])}<em>{e(C['float1'][1])}</em></div>
          <div class="float two">{e(C['float2'][0])}<em>{e(C['float2'][1])}</em></div>
        </div>
      </div>
    </section>

    <section class="trust" aria-label="자람 한자">
      <div class="wrap grid4">{trust}</div>
    </section>
{''.join(sections)}

    <section class="block">
      <div class="wrap">
        <div class="head">
          <p class="kicker">{C['data_k']}</p>
          <h2>{e(C['data_h'])}</h2>
        </div>
        <div class="grid2">{data}</div>
      </div>
    </section>

    <section class="wrap">
      <div class="tryBand">
        <div>
          <h2>{C['try_h']}</h2>
          <p>{e(C['try_p'])}</p>
        </div>
        <a class="pill" href="{DEMO}">{e(C['try_btn'])}</a>
      </div>
    </section>

    <section class="centerCta">
      <div class="wrap">
        <h2>{C['final_h']}</h2>
        <p>{e(C['final_p'])}</p>
        <div class="cta">{play_button(C['final_play'])}</div>
        <p class="micro">{e(C['note'])}</p>
      </div>
    </section>
  </main>

  <footer>
    <div class="wrap footerRow">
      <span>© 2026 Y&amp;O STUDIO · 자람 한자</span>
      <div class="footerLinks">{footer}</div>
    </div>
  </footer>
</body>
</html>
"""


def demo_page() -> str:
    """The frame around the web demo — same layout as shelftory/demo/index.html."""
    title = "자람 한자 체험판 — 설치 없이 둘러보기"
    desc = "자람 한자를 설치하지 않고 브라우저에서 바로 써 보세요. 18일 동안 공부한 예시 기록이 들어 있는 실제 앱 화면입니다."
    if PLAY:
        bar_play = f'<a class="play" href="{PLAY}">Google Play</a>'
        side_play = f'<a class="pill" href="{PLAY}">Google Play에서 받기</a>'
    else:
        bar_play = f'<span class="play">{C["soon_short"]}</span>'
        side_play = f'<span class="pill ghost" aria-disabled="true">{C["soon"]}</span>'
    return f"""<!doctype html>
<!-- Generated by tools/build_hanjatory_pages.py — edit that file, not this one. -->
<html lang="ko">
<head>
{head(title, desc, SITE + DEMO, ", viewport-fit=cover")}
  <style>
    :root{{
      --accent:{NAVY};--accent-soft:#E8EBF5;--point:{BLUE};--bg:#F7F6F1;--text:#1C1D22;--sub:#747783;--line:#E2E3EE;
    }}
    *{{box-sizing:border-box}}
    html,body{{height:100%}}
    body{{margin:0;background:var(--bg);color:var(--text);font-family:Inter,ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans KR","Apple SD Gothic Neo",sans-serif;line-height:1.6;-webkit-font-smoothing:antialiased;word-break:keep-all}}
    a{{color:inherit;text-decoration:none}}
    button{{font:inherit;cursor:pointer}}

    .layout{{min-height:100%;display:grid;grid-template-columns:minmax(0,420px) auto;gap:64px;align-items:center;justify-content:center;padding:40px 24px}}
    .back{{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;color:var(--point)}}
    .brand{{display:flex;align-items:center;gap:12px;margin:28px 0 0;font-size:22px;font-weight:850;letter-spacing:-.03em}}
    .brand img{{width:44px;height:44px;border-radius:12px;box-shadow:0 4px 12px rgba(27,36,80,.16)}}
    h1{{margin:18px 0 0;font-size:clamp(32px,4vw,44px);line-height:1.15;letter-spacing:-.045em}}
    .lead{{margin:16px 0 0;color:var(--sub);font-size:17px}}
    .tips{{margin:24px 0 0;padding:0;list-style:none;display:grid;gap:10px}}
    .tips li{{display:flex;gap:10px;font-size:15px}}
    .tips li::before{{content:"";flex:none;width:8px;height:8px;margin-top:9px;border-radius:50%;background:var(--point)}}
    .note{{margin:22px 0 0;padding:14px 16px;border-radius:14px;background:var(--accent-soft);color:#2A3878;font-size:14px}}
    .actions{{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}}
    .pill{{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 20px;border-radius:999px;border:0;background:var(--accent);color:#fff;font-weight:800;box-shadow:0 8px 18px rgba(27,36,80,.22)}}
    .pill.ghost{{background:#fff;color:var(--text);border:1px solid var(--line);box-shadow:none}}

    .phone{{position:relative;width:390px;height:min(844px,calc(100vh - 80px));min-height:640px;border-radius:52px;background:#17181F;padding:12px;box-shadow:0 36px 90px rgba(27,36,80,.2)}}
    .phone iframe{{display:block;width:100%;height:100%;border:0;border-radius:40px;background:#fff}}
    .loading{{position:absolute;inset:12px;border-radius:40px;display:grid;place-items:center;align-content:center;gap:6px;background:var(--bg);color:var(--sub);font-size:14px;text-align:center;transition:opacity .3s}}
    .loading.done{{opacity:0;pointer-events:none}}

    .bar{{display:none}}

    /* Phones: the app fills the screen under a slim bar. */
    @media (max-width:860px){{
      html,body{{overflow:hidden}}
      .layout{{display:block;height:100%;min-height:0;padding:0}}
      .intro{{display:none}}
      .bar{{display:flex;align-items:center;gap:8px;height:48px;padding:0 12px;padding-top:env(safe-area-inset-top);box-sizing:content-box;background:{NAVY};color:#fff;font-size:13px}}
      .bar b{{font-weight:800}}
      .bar span.t{{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#D5DDF2}}
      .bar a,.bar button,.bar .play{{flex:none;height:32px;padding:0 12px;border-radius:999px;border:1px solid rgba(255,255,255,.3);background:transparent;color:#fff;font-size:12px;font-weight:700;display:inline-flex;align-items:center}}
      .bar .play{{background:{SPROUT};border-color:{SPROUT};color:{NAVY}}}
      .phone{{width:100%;height:calc(100% - 48px - env(safe-area-inset-top));min-height:0;border-radius:0;padding:0;background:none;box-shadow:none}}
      .phone iframe,.loading{{border-radius:0}}
      .loading{{inset:0}}
    }}
  </style>
</head>
<body>
  <div class="bar">
    <a href="{PATH}" aria-label="자람 한자 소개">←</a>
    <span class="t"><b>체험판</b> · 입력한 내용은 저장되지 않아요</span>
    <button type="button" class="reset">처음부터</button>
    {bar_play}
  </div>

  <main class="layout">
    <section class="intro">
      <a class="back" href="{PATH}">← 자람 한자 소개</a>
      <div class="brand"><img src="/hanjatory/assets/app-icon.webp" alt="" width="44" height="44"><span>자람 한자</span></div>
      <h1>설치 없이,<br>실제 앱 그대로.</h1>
      <p class="lead">자람 한자를 브라우저에서 직접 눌러 보세요.</p>
      <ul class="tips">
        <li>처음 화면에서 어린이 · 학생 · 급수 준비 · 취미 중 하나를 골라 보세요 — 고른 학습자에 맞춰 화면이 달라져요</li>
        <li>18일 동안 공부한 예시 기록으로 시작해요. 오늘 탭에서 자람 나무를 확인해 보세요</li>
        <li>오늘 탭의 '오늘 학습'에서 복습 → 새 한자 → 한 번 더를 차례로 해 보세요</li>
        <li>연습 탭 › 놀이에서 한자 벽돌깨기 · 한자 비행기 같은 놀이를 해 보세요</li>
        <li>배우기 탭에서 명심보감 · 사자소학 같은 고전을 끊어 읽어 보세요</li>
      </ul>
      <p class="note">체험판에서 입력한 내용은 저장되지 않고, 새로고침하면 처음으로 돌아갑니다. 공부 알림과 백업 파일은 앱에서 사용할 수 있어요. 처음 여는 데 시간이 조금 걸려요.</p>
      <div class="actions">
        {side_play}
        <button type="button" class="pill ghost reset">처음부터 다시</button>
      </div>
    </section>

    <div class="phone">
      <iframe id="app" title="자람 한자" src="app/"></iframe>
      <div class="loading" id="loading">앱을 불러오는 중…<small>한자 글꼴과 획순 데이터를 받고 있어요</small></div>
    </div>
  </main>

  <script>
    (function () {{
      var frame = document.getElementById("app");
      var loading = document.getElementById("loading");
      frame.addEventListener("load", function () {{
        // The app needs a moment after load to open its database and read the hanja data.
        setTimeout(function () {{ loading.classList.add("done"); }}, 1500);
      }});
      document.querySelectorAll(".reset").forEach(function (b) {{
        b.addEventListener("click", function () {{
          loading.classList.remove("done");
          frame.src = "app/?t=" + Date.now();
        }});
      }});
    }})();
  </script>
</body>
</html>
"""


def main():
    for out, html in ((ROOT / "hanjatory/index.html", page()), (ROOT / "hanjatory/demo/index.html", demo_page())):
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()

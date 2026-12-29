# -*- coding: utf-8 -*-
"""2026 TA/Company 분석 HTML 생성. 건수는 모두 update_2026_list.py의 ROWS에서 계산한다.
ROWS에 약을 추가하면 BIG_PHARMA(빅파마인 경우), 종양이면 ONC_TYPE, 그리고 INSIGHTS 문구를 함께 갱신할 것."""
from collections import Counter, defaultdict
from pathlib import Path
from update_2026_list import ROWS

UPDATED = "2026-12-29"
OUT = Path(__file__).parent / "FDA 2026 Novel Drugs - TA and Company Analysis.html"

# 약물명 -> 빅파마 표시명. 여기에 없으면 Biotech(중소·전문 제약사 포함)로 분류
BIG_PHARMA = {
    "Lynavoy": "GSK", "Utebzi": "GSK", "Jideytro": "GSK", "Hibsago": "GSK", "Nelkarmi": "GSK",
    "Idvynso": "Merck", "Lipfendra": "Merck",
    "Baxfendy": "AstraZeneca", "Etcamah": "AstraZeneca", "Klygefa": "AstraZeneca",
    "Orzeyful": "Takeda", "Mimrylo": "Takeda", "Decnupaz": "AbbVie", "Juvmo": "AbbVie",
    "Foundayo": "Eli Lilly", "Onswik": "Eli Lilly", "Awiqli": "Novo Nordisk", "Glemway": "Novo Nordisk",
    "Ambelvist": "Bayer", "Sunharbo": "Bayer", "Pasatru": "Regeneron", "Livsayis": "Regeneron",
    "Veppanu": "Pfizer / Arvinas", "Hepcludex": "Gilead Sciences", "Xocova": "Shionogi",
    "Icotyde": "Janssen Biotech / J&J", "Simtriyo": "Otsuka", "Zenbexus": "Bristol Myers Squibb",
    "Pimjetmi": "Merck KGaA / EMD Serono", "Wilserdly": "Roche / Genentech",
    "Infilbray": "Sanofi", "Khondaya": "Novartis",
}
ONC_TYPE = {
    "Veppanu": "Breast Cancer (유방암)", "Revtorpyk": "Breast Cancer (유방암)", "Etcamah": "Breast Cancer (유방암)",
    "Wilserdly": "Breast Cancer (유방암)", "Jideytro": "NSCLC, ROS1+/ALK+ (비소세포폐암)", "Nelkarmi": "NSCLC, ROS1+/ALK+ (비소세포폐암)",
    "Lifyorli": "Ovarian Cancer (난소암)", "Beqalzi": "Mantle Cell Lymphoma (MCL)",
    "Decnupaz": "BPDCN (형질세포양수지상세포종양)", "Zenbexus": "Multiple Myeloma (다발골수종)",
    "Rasonque": "Pancreatic Cancer (췌장암)", "Lyrfigtu": "Cholangiocarcinoma, FGFR2+ (담관암)",
    "Mimrylo": "Polycythemia Vera (진성적혈구증가증)", "Pimjetmi": "TGCT (건활막거대세포종)",
    "Ekitna": "GIST (위장관기질종양)", "Velexbru": "Primary CNS Lymphoma (원발성 중추신경계 림프종)",
}
COLORS = {
    "Oncology / Hematology": "#c8303a", "Rare Disease": "#e07020", "Infectious Disease": "#2657a8",
    "Endocrinology / Metabolic": "#3e8e6e", "Cardiovascular": "#1a6e4a", "Neurology": "#7a5ea8",
    "Diagnostic / Radiology": "#b0a0d0", "Dermatology": "#56b38a", "Psychiatry / CNS": "#9b5ccc",
    "Rheumatology / Immunology": "#a0522d", "Hepatology": "#4a90e2", "Anesthesiology": "#88b8ef",
    "Nephrology / Immunology": "#d4a017", "Ophthalmology": "#6ba3c9",
}


def ta_group(ta):
    if ta.startswith("Endocrinology"):
        return "Endocrinology / Metabolic"
    for g in ("Oncology", "Rare Disease", "Infectious Disease", "Neurology", "Dermatology"):
        if ta.startswith(g):
            return "Oncology / Hematology" if g == "Oncology" else g
    return ta


names = [r[1] for r in ROWS]
total = len(ROWS)
ta = {r[1]: ta_group(r[5]) for r in ROWS}
assert set(BIG_PHARMA) <= set(names) and set(ta.values()) <= set(COLORS)
assert set(ONC_TYPE) == {n for n in names if ta[n] == "Oncology / Hematology"}
n_ta = Counter(ta.values())
ta_big = Counter(ta[n] for n in BIG_PHARMA)
n_big, n_bio = len(BIG_PHARMA), total - len(BIG_PHARMA)
pct_big = n_big / total * 100
accel = [r[1] for r in ROWS if r[10].startswith("Accelerated Approval")]
pending = [r[1] for r in ROWS if not r[9]]
onc = Counter(ONC_TYPE[n] for n in names if n in ONC_TYPE)
first, last = ROWS[0], ROWS[-1]


def esc(s):
    return s.replace("&", "&amp;")


def bars(counter, color):
    mx = max(counter.values())
    return "\n".join(
        f'  <div class="bar-row">\n    <div class="bar-label">{k}</div>\n'
        f'    <div class="bar-track"><div class="bar-fill" style="width:{v / mx * 100:.0f}%;background:{color(k)}"></div></div>\n'
        f'    <div class="bar-count">{v}</div>\n  </div>' for k, v in counter.most_common())


big_groups = defaultdict(list)
for n in names:
    if n in BIG_PHARMA:
        big_groups[BIG_PHARMA[n]].append(n)
big_li = "\n".join(f"        <li>{esc(c)} ({len(d)}) — {', '.join(d)}</li>"
                   for c, d in sorted(big_groups.items(), key=lambda x: -len(x[1])))
bio_li = "\n".join(f"        <li>{esc(r[6])} (1) — {r[1]}</li>" for r in ROWS if r[1] not in BIG_PHARMA)
cross = "\n".join(f"      <tr><td>{k}</td><td>{ta_big[k]}</td><td>{v - ta_big[k]}</td><td>{v}</td></tr>"
                  for k, v in n_ta.most_common())
onc_text = " — ".join(f"{r[1]}({r[2]}, {ONC_TYPE[r[1]].split('(')[-1].rstrip(')')})" for r in ROWS if r[1] in ONC_TYPE)
o, rd, nr, cv = (n_ta[k] for k in ("Oncology / Hematology", "Rare Disease", "Neurology", "Cardiovascular"))

INSIGHTS = [
    (f"① 종양학 1위 유지 ({o}/{total}, {o / total:.0%}) — 유방암 {onc['Breast Cancer (유방암)']}건",
     "10월 이후 Pimjetmi(건활막거대세포종), Wilserdly(유방암), Nelkarmi(ALK 양성 폐암), Ekitna(위장관기질종양), Velexbru(원발성 중추신경계 림프종) 5건이 추가됐다. "
     "유방암에서는 ESR1 변이를 겨냥한 약이 Veppanu·Etcamah·Wilserdly 3건으로 늘었고, Wilserdly는 별도 신청(NDA 221325)으로 조기 유방암 보조요법까지 승인받았다."),
    (f"② Big Pharma {n_big} : Biotech {n_bio} — 빅파마가 다시 앞섬",
     f"9월 말 22:23이던 비율이 10월 이후 16건 중 10건이 빅파마에서 나오며 {n_big}:{n_bio}({pct_big:.0f}% : {100 - pct_big:.0f}%)로 바뀌었다. GSK가 5건으로 가장 많다(Nuvalent의 Jideytro·Nelkarmi 포함). "
     f"희귀질환은 여전히 바이오텍 중심({rd - ta_big['Rare Disease']}/{rd})이고, 신경과 {nr}건은 모두 빅파마다."),
    (f"③ 가속승인 {len(accel)}건 ({len(accel) / total:.0%}) — 이전 집계(2건) 정정",
     f"{', '.join(accel)}. FDA의 CDER 가속승인 목록(2026-09-30 기준), 종양 가속승인 페이지(2026-12-22 기준), 최신 라벨로 확인했다. "
     "이전 버전은 Trutakna·Zenbexus 2건만 표시했으나, 9월 말까지 이미 8건이었다. 단일군 임상으로 승인된 Lyrfigtu·Jideytro는 CDER 목록에 없어 가속승인이 아니다."),
    ("④ 전신 중증근무력증, 5일 사이 C5 표적 신약 2종",
     "Klygefa(주 1회 자가 피하주사, AstraZeneca/Alexion)와 Livsayis(연 4회 투여하는 이 질환 최초의 siRNA, Regeneron)가 11/13과 11/18에 잇따라 승인됐다. "
     "같은 표적(보체 C5)을 서로 다른 기술과 투여 간격으로 공략하는 경쟁 구도다."),
    (f"⑤ 심혈관 {cv}건 — 새 기전의 경구약이 잇따라",
     "Sunharbo(asundexian)는 최초의 Factor XIa 억제제로, 3상에서 주요 출혈 증가 없이 허혈성 뇌졸중을 26% 줄였다. "
     "고혈압에서는 5월 Baxfendy에 이어 Lohypto가 두 번째 알도스테론 합성효소 억제제로 승인됐다. 비만에서는 Glemway(semaglutide+cagrilintide)가 최초의 GLP-1·아밀린 복합제로 나왔다."),
    (f"⑥ 희귀질환 {rd}건 — 질환 최초 치료제 2종 포함",
     "Welgemda(지대형 근이영양증 2I/R9 최초 치료제), Infilbray(제3형 고셔병 신경 증상 최초 치료제), Lembaz(니만-피크병 C형, 외부 대조군 대비 생존 연장)가 추가됐다. "
     f"FDA 리뷰 문서는 {total}건 중 {total - len(pending)}건이 게시됐고, 미게시 {len(pending)}건({', '.join(pending)})은 모두 11월 중순 이후 승인분이다."),
]
cards = "\n".join(f'    <div class="insight-card">\n      <strong>{t}</strong>\n      {b}\n    </div>' for t, b in INSIGHTS)

CSS = """@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css');

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: "Pretendard", "Segoe UI", -apple-system, "Apple SD Gothic Neo", Arial, sans-serif;
  font-size: 13px;
  background: #f0f2f7;
  color: #1f2328;
  -webkit-font-smoothing: antialiased;
}

.page-wrap {
  max-width: 1400px;
  margin: 0 auto;
  padding: 32px 24px;
}

header {
  background: linear-gradient(135deg, #1a3a6e 0%, #2657a8 100%);
  color: #fff;
  padding: 28px 36px 24px;
  border-radius: 12px;
  margin-bottom: 20px;
  box-shadow: 0 4px 16px rgba(26,58,110,0.18);
}
header h1 { font-size: 24px; font-weight: 700; letter-spacing: -0.03em; margin-bottom: 6px; }
header p { font-size: 13px; opacity: 0.82; line-height: 1.6; }

.section {
  background: #fff;
  border-radius: 12px;
  padding: 24px 28px;
  margin-bottom: 20px;
  box-shadow: 0 2px 12px rgba(26,58,110,0.08);
}
.section h2 {
  font-size: 16px;
  font-weight: 700;
  color: #16243f;
  margin-bottom: 18px;
  padding-bottom: 10px;
  border-bottom: 2px solid #e8ecf3;
  letter-spacing: -0.02em;
}

/* Bar chart */
.bar-row {
  display: flex;
  align-items: center;
  margin-bottom: 8px;
  gap: 10px;
}
.bar-label {
  width: 220px;
  flex-shrink: 0;
  font-size: 12.5px;
  color: #3a4a6b;
  text-align: right;
  letter-spacing: -0.01em;
}
.bar-track {
  flex-grow: 1;
  background: #eef0f5;
  border-radius: 5px;
  height: 22px;
  overflow: hidden;
}
.bar-fill {
  height: 100%;
  border-radius: 5px;
  transition: width 0.4s ease;
}
.bar-count {
  width: 28px;
  text-align: right;
  font-size: 12px;
  font-weight: 700;
  color: #16243f;
  flex-shrink: 0;
}

/* Pct bar */
.pct-bar {
  display: flex;
  border-radius: 8px;
  overflow: hidden;
  height: 34px;
  font-size: 12.5px;
  font-weight: 700;
  color: #fff;
}
.pct-seg {
  display: flex;
  align-items: center;
  padding: 0 14px;
  white-space: nowrap;
}

/* Company grid */
.company-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin-top: 16px;
}
.company-block {
  border-radius: 8px;
  padding: 14px 16px;
}
.company-block.big { background: #f0f3fa; border: 1px solid #c8d4ea; }
.company-block.bio { background: #f0faf4; border: 1px solid #b8dfc8; }
.company-block h3 { font-size: 13px; font-weight: 700; margin-bottom: 10px; color: #16243f; }
.co-list { list-style: none; font-size: 12px; color: #3a4a6b; line-height: 1.9; }

/* Cross-table */
.cross-table { margin-top: 0; }
.cross-table table { width: 100%; border-collapse: collapse; font-size: 13px; }
.cross-table th {
  background: #2657a8;
  color: #fff;
  padding: 9px 14px;
  font-weight: 600;
  text-align: center;
  letter-spacing: -0.01em;
}
.cross-table td {
  padding: 9px 14px;
  border-bottom: 1px solid #e8ecf3;
  text-align: center;
}
.cross-table td:first-child { text-align: left; color: #16243f; font-weight: 600; }
.cross-table tr.total-row td { font-weight: 700; background: #f4f7fd; }

/* Insights */
.insights-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
}
.insight-card {
  background: #f7f9fd;
  border: 1px solid #dce5f5;
  border-left: 4px solid #2657a8;
  border-radius: 8px;
  padding: 14px 16px;
  font-size: 12.5px;
  line-height: 1.7;
  color: #2a3548;
}
.insight-card strong { display: block; font-size: 13px; color: #16243f; margin-bottom: 6px; }
"""

html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>FDA 2026 Novel Drugs - TA and Company Analysis</title>
<style>
{CSS}</style>
</head>
<body>
<div class="page-wrap">

<header>
  <h1>FDA 2026 Novel Drugs — Therapeutic Area &amp; Company Analysis</h1>
  <p>Content current as of {UPDATED} &nbsp;|&nbsp; Total {total} novel approvals (through {last[3]}, {last[1]}) &nbsp;|&nbsp;
     Source: <a href="FDA Novel Drug Approvals 2026 Dashboard.html" style="color:#a8c4ff">FDA Novel Drug Approvals 2026 Dashboard</a></p>
</header>

<div class="section">
  <h2>📊 Therapeutic Area Breakdown (전체 {total}건)</h2>
{bars(n_ta, COLORS.get)}
</div>

<div class="section">
  <h2>🎗 Oncology / Hematology 세부 분류 ({o}건)</h2>
{bars(onc, lambda k: "#c8303a")}
  <p style="font-size:11.5px;color:#6a7a9b;margin-top:12px;">
    {onc_text}
  </p>
</div>

<div class="section">
  <h2>🏢 Company Type – Big Pharma vs Biotech</h2>
  <div class="pct-bar" style="margin-bottom:20px;">
    <div class="pct-seg" style="width:{pct_big:.1f}%;background:#16243f;">Big Pharma {n_big} ({pct_big:.0f}%)</div>
    <div class="pct-seg" style="width:{100 - pct_big:.1f}%;background:#2657a8;">Biotech {n_bio} ({100 - pct_big:.0f}%)</div>
  </div>
  <div class="company-grid">
    <div class="company-block big">
      <h3>🏦 Big Pharma ({n_big}건)</h3>
      <ul class="co-list">
{big_li}
      </ul>
    </div>
    <div class="company-block bio">
      <h3>🔬 Biotech ({n_bio}건)</h3>
      <ul class="co-list">
{bio_li}
      </ul>
    </div>
  </div>
</div>

<div class="section cross-table">
  <h2>📋 TA × Company Type 교차 분석</h2>
  <table>
    <thead>
      <tr><th>Therapeutic Area</th><th>Big Pharma</th><th>Biotech</th><th>Total</th></tr>
    </thead>
    <tbody>
{cross}
      <tr class="total-row"><td>합계</td><td>{n_big}</td><td>{n_bio}</td><td>{total}</td></tr>
    </tbody>
  </table>
</div>

<div class="section">
  <h2>💡 Key Insights – 2026 FDA Novel Drugs (연중 누계, ~12월 18일)</h2>
  <div class="insights-grid">

{cards}

  </div>
</div>

</div>
</body>
</html>
"""
OUT.write_text(html, encoding="utf-8")
print(f"wrote {OUT.name}: {total} (Big {n_big} / Bio {n_bio}), accel {len(accel)}")
print(dict(n_ta))

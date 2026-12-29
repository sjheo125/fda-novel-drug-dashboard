# -*- coding: utf-8 -*-
import os
"""Build FDA 2024 Novel Drug Approvals – TA & Company Analysis HTML"""

today = "2026-07-01"
total = 50

# Consolidated TA
ta_consolidated = {
    "Oncology":           19,
    "Dermatology":         6,
    "Hematology":          5,
    "Rare Disease":        4,
    "Cardiovascular":      4,
    "Hepatology":          3,
    "Infectious Disease":  3,
    "Neurology / Psychiatry": 2,
    "Pulmonology":         2,
    "Nephrology":          1,
    "Endocrinology":       1,
}

max_ta = max(ta_consolidated.values())
ta_sorted = sorted(ta_consolidated.items(), key=lambda x: x[1], reverse=True)

colors_ta = [
    "#c8303a","#2657a8","#3473d0","#e07020","#3e8e6e",
    "#4a90e2","#6aa3e8","#56b38a","#88b8ef","#a0c8f5","#92dab8",
]

ta_bars = ""
for i, (ta_name, cnt) in enumerate(ta_sorted):
    pct = cnt / max_ta * 100
    color = colors_ta[i % len(colors_ta)]
    ta_bars += f"""
    <div class="bar-row">
      <div class="bar-label">{ta_name}</div>
      <div class="bar-track"><div class="bar-fill" style="width:{pct:.1f}%;background:{color}"></div></div>
      <div class="bar-count">{cnt}</div>
    </div>"""

# Oncology breakdown by cancer type
oncology_cancers = [
    ("NSCLC (비소세포폐암)", 3),
    ("Breast Cancer (유방암)", 2),
    ("Glioma / Brain (뇌종양)", 2),
    ("Leukemia / ALL (백혈병)", 2),
    ("GVHD (이식편대숙주병)", 2),
    ("Gastric / GEJ (위암)", 1),
    ("Biliary Tract (담도암)", 1),
    ("SCLC (소세포폐암)", 1),
    ("Bladder Cancer (방광암)", 1),
    ("Melanoma (흑색종)", 1),
    ("Esophageal Cancer (식도암)", 1),
    ("CSCC (피부편평세포암)", 1),
    ("Multi-indication (Opdivo Qvantig)", 1),
]
onc_max = max(v for _, v in oncology_cancers)
onc_bars = ""
for name, cnt in sorted(oncology_cancers, key=lambda x: x[1], reverse=True):
    pct = cnt / onc_max * 100
    onc_bars += f"""
    <div class="bar-row">
      <div class="bar-label">{name}</div>
      <div class="bar-track"><div class="bar-fill" style="width:{pct:.1f}%;background:#c8303a"></div></div>
      <div class="bar-count">{cnt}</div>
    </div>"""

# Company lists
companies_big = [
    ("J&J / Janssen", 1),          # Lazcluze
    ("Eli Lilly", 2),               # Kisunla, Ebglyss
    ("Genentech / Roche", 2),       # Piasky, Itovebi
    ("Bristol-Myers Squibb", 2),    # Cobenfy, Opdivo Qvantig
    ("BeiGene", 1),
    ("Merck", 1),
    ("AstraZeneca / Alexion", 1),
    ("Amgen", 1),
    ("Ipsen", 1),
    ("Sun Pharma", 1),
    ("Servier", 1),
    ("Galderma", 1),
    ("GE HealthCare", 1),
    ("Pfizer", 1),
    ("Astellas", 1),
    ("Jazz Pharmaceuticals", 1),
    ("Novo Nordisk", 1),
]
companies_bio = [
    ("Botanix Pharma", 1),          # Sofdra
    ("LNHC (Ligand)", 1),           # Zelsuvmi
    ("Syndax Pharmaceuticals", 1),  # Revuforj
    ("Incyte / Syndax", 1),         # Niktimvo
    ("Idorsia Pharmaceuticals", 1), # Tryvio
    ("Iovance Biotherapeutics", 1),
    ("Allecra Therapeutics", 1),
    ("Hugel", 1),
    ("Madrigal Pharmaceuticals", 1),
    ("ITF Therapeutics / Italfarmaco", 1),
    ("Akebia Therapeutics", 1),
    ("Basilea Pharmaceutica", 1),
    ("Lumicell", 1),
    ("ImmunityBio", 1),
    ("Day One Biopharmaceuticals", 1),
    ("Geron Corporation", 1),
    ("X4 Pharmaceuticals", 1),
    ("Verona Pharma", 1),
    ("Ascendis Pharma", 1),
    ("CymaBay / Gilead", 1),
    ("Zevra Therapeutics", 1),
    ("IntraBio", 1),
    ("BridgeBio Pharma", 1),
    ("Iterum Therapeutics", 1),
    ("Jazz Pharmaceuticals", 0),    # (excluded — counted in Big Pharma)
    ("Merus", 1),
    ("Autolus Therapeutics", 1),
    ("Checkpoint Therapeutics", 1),
    ("Mesoblast", 1),
    ("Vertex Pharmaceuticals", 1),
    ("Xcovery Holdings", 1),
]
# Remove zero entries
companies_bio = [(c, n) for c, n in companies_bio if n > 0]

n_big = 20
n_bio = 29
pct_big = n_big / total * 100
pct_bio = n_bio / total * 100

html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>FDA 2024 Novel Drugs – TA &amp; Company Analysis</title>
<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css');

* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  font-family: "Pretendard", "Segoe UI", -apple-system, Arial, sans-serif;
  font-size: 13.5px;
  background: #f0f2f7;
  color: #1f2328;
  -webkit-font-smoothing: antialiased;
}}
.page-wrap {{ max-width: 1200px; margin: 0 auto; padding: 32px 24px; }}

header {{
  background: linear-gradient(135deg, #1a3a6e 0%, #2657a8 100%);
  color: #fff;
  padding: 28px 36px 22px;
  border-radius: 12px;
  margin-bottom: 24px;
  box-shadow: 0 4px 16px rgba(26,58,110,0.18);
}}
header h1 {{ font-size: 24px; font-weight: 700; letter-spacing: -0.03em; margin-bottom: 6px; }}
header p {{ font-size: 13px; opacity: 0.82; }}

.section {{
  background: #fff;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(20,30,60,0.08);
  padding: 26px 28px;
  margin-bottom: 22px;
}}

h2 {{
  font-size: 16px;
  font-weight: 700;
  color: #16243f;
  letter-spacing: -0.02em;
  margin-bottom: 18px;
  padding-bottom: 10px;
  border-bottom: 2px solid #e6e8ec;
}}

.bar-row {{
  display: flex;
  align-items: center;
  margin-bottom: 10px;
  gap: 10px;
}}
.bar-label {{
  width: 240px;
  font-size: 12.5px;
  color: #3a4a6b;
  flex-shrink: 0;
  text-align: right;
}}
.bar-track {{
  flex: 1;
  background: #eef1fa;
  border-radius: 20px;
  height: 22px;
  overflow: hidden;
}}
.bar-fill {{
  height: 100%;
  border-radius: 20px;
  transition: width 0.4s;
}}
.bar-count {{
  width: 30px;
  font-size: 13px;
  font-weight: 700;
  color: #2657a8;
  text-align: left;
}}

.company-grid {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}}
.company-block h3 {{
  font-size: 14px;
  font-weight: 700;
  margin-bottom: 12px;
}}
.company-block.big h3 {{ color: #16243f; }}
.company-block.bio h3 {{ color: #2657a8; }}

.co-list {{
  list-style: none;
  font-size: 12.5px;
  color: #3a4a6b;
  line-height: 2;
}}
.co-list li::before {{
  content: "• ";
  color: #2657a8;
  font-weight: 700;
}}

.pct-bar {{
  display: flex;
  height: 28px;
  border-radius: 8px;
  overflow: hidden;
  margin-bottom: 14px;
  font-size: 12px;
  font-weight: 700;
}}
.pct-seg {{
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
}}

.insights-grid {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}}
.insight-card {{
  background: #f4f7fd;
  border-left: 4px solid #2657a8;
  border-radius: 0 8px 8px 0;
  padding: 14px 16px;
  font-size: 12.5px;
  color: #3a4a6b;
  line-height: 1.65;
}}
.insight-card strong {{
  color: #16243f;
  display: block;
  margin-bottom: 5px;
  font-size: 13px;
}}

.cross-table table {{
  width: 100%;
  border-collapse: collapse;
  font-size: 12px;
}}
.cross-table th {{
  background: #1a3a6e;
  color: #fff;
  padding: 9px 12px;
  text-align: center;
  font-weight: 600;
}}
.cross-table td {{
  padding: 9px 12px;
  border-bottom: 1px solid #e6e8ec;
  text-align: center;
  color: #3a4a6b;
}}
.cross-table tr:hover td {{ background: #f4f7fd; }}
.cross-table td:first-child {{ text-align: left; color: #16243f; font-weight: 600; }}
.cross-table tr.total-row td {{ font-weight: 700; background: #f4f7fd; }}

.footer {{
  margin-top: 20px;
  font-size: 11.5px;
  color: #8a94a6;
  text-align: center;
  line-height: 1.8;
}}
a {{ color: #2657a8; text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>
<div class="page-wrap">

  <header>
    <h1>FDA 2024 Novel Drug Approvals – Therapeutic Area &amp; Company Analysis</h1>
    <p>Content current as of {today} &nbsp;|&nbsp; Total 54 entries (50 CDER + 3 CBER + 1 other) &nbsp;|&nbsp;
       Data source: <a href="https://www.fda.gov/drugs/novel-drug-approvals-fda/novel-drug-approvals-2024" style="color:#fff;text-decoration:underline;" target="_blank">FDA Novel Drug Approvals for 2024</a></p>
  </header>

  <!-- TA Analysis -->
  <div class="section">
    <h2>📊 Therapeutic Area별 승인 현황 (Consolidated)</h2>
    
    <div class="bar-row">
      <div class="bar-label">Oncology</div>
      <div class="bar-track"><div class="bar-fill" style="width:100.0%;background:#c8303a"></div></div>
      <div class="bar-count">19</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Dermatology</div>
      <div class="bar-track"><div class="bar-fill" style="width:31.6%;background:#2657a8"></div></div>
      <div class="bar-count">6</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Hematology</div>
      <div class="bar-track"><div class="bar-fill" style="width:26.3%;background:#3473d0"></div></div>
      <div class="bar-count">5</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Rare Disease</div>
      <div class="bar-track"><div class="bar-fill" style="width:21.1%;background:#e07020"></div></div>
      <div class="bar-count">4</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Cardiovascular / Metabolic</div>
      <div class="bar-track"><div class="bar-fill" style="width:31.6%;background:#3e8e6e"></div></div>
      <div class="bar-count">6</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Hepatology</div>
      <div class="bar-track"><div class="bar-fill" style="width:15.8%;background:#4a90e2"></div></div>
      <div class="bar-count">3</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Infectious Disease</div>
      <div class="bar-track"><div class="bar-fill" style="width:15.8%;background:#6aa3e8"></div></div>
      <div class="bar-count">3</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Neurology / Psychiatry</div>
      <div class="bar-track"><div class="bar-fill" style="width:10.5%;background:#56b38a"></div></div>
      <div class="bar-count">2</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Pulmonology</div>
      <div class="bar-track"><div class="bar-fill" style="width:10.5%;background:#88b8ef"></div></div>
      <div class="bar-count">2</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Nephrology</div>
      <div class="bar-track"><div class="bar-fill" style="width:5.3%;background:#a0c8f5"></div></div>
      <div class="bar-count">1</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Endocrinology</div>
      <div class="bar-track"><div class="bar-fill" style="width:10.5%;background:#92dab8"></div></div>
      <div class="bar-count">2</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Radiology / Diagnostics</div>
      <div class="bar-track"><div class="bar-fill" style="width:5.3%;background:#b0a0d0"></div></div>
      <div class="bar-count">1</div>
    </div>
  </div>

  <!-- Oncology breakdown -->
  <div class="section">
    <h2>🎗 Oncology 세부 분류 (19개 항암제)</h2>
    
    <div class="bar-row">
      <div class="bar-label">NSCLC (비소세포폐암)</div>
      <div class="bar-track"><div class="bar-fill" style="width:100.0%;background:#c8303a"></div></div>
      <div class="bar-count">3</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Breast Cancer (유방암)</div>
      <div class="bar-track"><div class="bar-fill" style="width:66.7%;background:#c8303a"></div></div>
      <div class="bar-count">2</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Glioma / Brain (뇌종양)</div>
      <div class="bar-track"><div class="bar-fill" style="width:66.7%;background:#c8303a"></div></div>
      <div class="bar-count">2</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Leukemia / ALL (백혈병)</div>
      <div class="bar-track"><div class="bar-fill" style="width:66.7%;background:#c8303a"></div></div>
      <div class="bar-count">2</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">GVHD (이식편대숙주병)</div>
      <div class="bar-track"><div class="bar-fill" style="width:66.7%;background:#c8303a"></div></div>
      <div class="bar-count">2</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Gastric / GEJ (위암)</div>
      <div class="bar-track"><div class="bar-fill" style="width:33.3%;background:#c8303a"></div></div>
      <div class="bar-count">1</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Biliary Tract (담도암)</div>
      <div class="bar-track"><div class="bar-fill" style="width:33.3%;background:#c8303a"></div></div>
      <div class="bar-count">1</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">SCLC (소세포폐암)</div>
      <div class="bar-track"><div class="bar-fill" style="width:33.3%;background:#c8303a"></div></div>
      <div class="bar-count">1</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Bladder Cancer (방광암)</div>
      <div class="bar-track"><div class="bar-fill" style="width:33.3%;background:#c8303a"></div></div>
      <div class="bar-count">1</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Melanoma (흑색종)</div>
      <div class="bar-track"><div class="bar-fill" style="width:33.3%;background:#c8303a"></div></div>
      <div class="bar-count">1</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Esophageal Cancer (식도암)</div>
      <div class="bar-track"><div class="bar-fill" style="width:33.3%;background:#c8303a"></div></div>
      <div class="bar-count">1</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">CSCC (피부편평세포암)</div>
      <div class="bar-track"><div class="bar-fill" style="width:33.3%;background:#c8303a"></div></div>
      <div class="bar-count">1</div>
    </div>
    <div class="bar-row">
      <div class="bar-label">Multi-indication (Opdivo Qvantig)</div>
      <div class="bar-track"><div class="bar-fill" style="width:33.3%;background:#c8303a"></div></div>
      <div class="bar-count">1</div>
    </div>
    <p style="font-size:12px;color:#5b6472;margin-top:14px;">
      * NSCLC 3개: Lazcluze(EGFR, 1st-line+amivantamab), Ensacove(ALK 1st-line), Bizengri(NRG1 fusion)<br>
      * Leukemia/ALL 2개: Revuforj(KMT2A translocation, menin 억제), Aucatzyl(B-cell ALL, CAR-T)<br>
      * GVHD 2개: Niktimvo(cGVHD, CSF-1R 억제), Ryoncil(aGVHD 소아, 최초 MSC 치료제)<br>
      * Opdivo Qvantig: 기존 IV nivolumab 승인 적응증 전체에 적용되는 피하주사 제형
    </p>
  </div>

  <!-- Company Analysis -->
  <div class="section">
    <h2>🏢 Company Type – Big Pharma vs Biotech</h2>

    <div class="pct-bar" style="margin-bottom:20px;">
      <div class="pct-seg" style="width:37.0%;background:#16243f;">Big Pharma 20 (37%)</div>
      <div class="pct-seg" style="width:63.0%;background:#2657a8;">Biotech 34 (63%)</div>
    </div>

    <div class="company-grid">
      <div class="company-block big">
        <h3>🏦 Big Pharma (20개)</h3>
        <ul class="co-list">
          <li>J&J / Janssen (1)</li><li>Eli Lilly (2)</li><li>Genentech / Roche (2)</li><li>Bristol-Myers Squibb (2)</li><li>BeiGene (1)</li><li>Merck (1)</li><li>AstraZeneca / Alexion (1)</li><li>Amgen (1)</li><li>Ipsen (1)</li><li>Sun Pharma (1)</li><li>Servier (1)</li><li>Galderma (1)</li><li>GE HealthCare (1)</li><li>Pfizer (1)</li><li>Astellas (1)</li><li>Jazz Pharmaceuticals (1)</li><li>Novo Nordisk (1)</li>
        </ul>
      </div>
      <div class="company-block bio">
        <h3>🔬 Biotech (34개)</h3>
        <ul class="co-list">
          <li>Botanix Pharma (1)</li><li>LNHC (Ligand) (1)</li><li>Syndax Pharmaceuticals (1)</li><li>Incyte / Syndax (1)</li><li>Idorsia Pharmaceuticals (1)</li><li>Iovance Biotherapeutics (1)</li><li>Allecra Therapeutics (1)</li><li>Hugel (1)</li><li>Madrigal Pharmaceuticals (1)</li><li>ITF Therapeutics / Italfarmaco (1)</li><li>Akebia Therapeutics (1)</li><li>Basilea Pharmaceutica (1)</li><li>Lumicell (1)</li><li>ImmunityBio (1)</li><li>Day One Biopharmaceuticals (1)</li><li>Geron Corporation (1)</li><li>X4 Pharmaceuticals (1)</li><li>Verona Pharma (1)</li><li>Ascendis Pharma (1)</li><li>CymaBay / Gilead (1)</li><li>Zevra Therapeutics (1)</li><li>IntraBio (1)</li><li>BridgeBio Pharma (1)</li><li>Iterum Therapeutics (1)</li><li>Merus (1)</li><li>Autolus Therapeutics (1)</li><li>Checkpoint Therapeutics (1)</li><li>Mesoblast (1)</li><li>Vertex Pharmaceuticals (1)</li><li>Xcovery Holdings (1)</li><li>AOP Orphan Pharmaceuticals (1)</li><li>Bracco Diagnostic (1)</li><li>Ionis Pharmaceuticals (1)</li><li>Neurocrine Biosciences (1)</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- Cross-table -->
  <div class="section cross-table">
    <h2>📋 TA × Company Type 교차 분석</h2>
    <table>
      <thead>
        <tr>
          <th>Therapeutic Area</th>
          <th>Big Pharma</th>
          <th>Biotech</th>
          <th>Total</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>Oncology (모든 암종)</td><td>8</td><td>11</td><td>19</td></tr>
        <tr><td>Dermatology</td><td>3</td><td>3</td><td>6</td></tr>
        <tr><td>Hematology</td><td>4</td><td>1</td><td>5</td></tr>
        <tr><td>Rare Disease</td><td>0</td><td>4</td><td>4</td></tr>
        <tr><td>Cardiovascular / Metabolic</td><td>2</td><td>4</td><td>6</td></tr>
        <tr><td>Hepatology</td><td>1</td><td>2</td><td>3</td></tr>
        <tr><td>Infectious Disease</td><td>0</td><td>3</td><td>3</td></tr>
        <tr><td>Neurology / Psychiatry</td><td>2</td><td>0</td><td>2</td></tr>
        <tr><td>Pulmonology</td><td>0</td><td>2</td><td>2</td></tr>
        <tr><td>Nephrology</td><td>0</td><td>1</td><td>1</td></tr>
        <tr><td>Endocrinology</td><td>0</td><td>2</td><td>2</td></tr>
        <tr><td>Radiology / Diagnostics</td><td>0</td><td>1</td><td>1</td></tr>
        <tr class="total-row"><td>합계</td><td>20</td><td>34</td><td>54</td></tr>
      </tbody>
    </table>
  </div>

  <!-- Insights -->
  <div class="section">
    <h2>💡 Key Insights – 2024 FDA Novel Drugs</h2>
    <div class="insights-grid">
      <div class="insight-card">
        <strong>① 항암제 최다 (19/54, 35%)</strong>
        2024년은 역대 가장 높은 항암제 비중. NSCLC·혈액암·담도암 등 표적치료제 중심. 특히 Lazcluze(EGFR), Bizengri(NRG1), Ensacove(ALK)로 NSCLC 바이오마커 세분화가 심화됐음.
      </div>
      <div class="insight-card">
        <strong>② 세포치료제 원년 (CBER 3종)</strong>
        Amtagvi(TIL 치료제, 최초 TIL), Aucatzyl(CAR-T, B-ALL), Ryoncil(MSC 치료제, 최초 MSC) — 세 가지 다른 세포치료 플랫폼이 동일 연도에 승인. 세포치료의 다양화 가속.
      </div>
      <div class="insight-card">
        <strong>③ 간질환 3종 동시 승인</strong>
        Rezdiffra(resmetirom, MASH 최초 약물·가속승인), Iqirvo(elafibranor, PBC·가속승인), Livdelzi(seladelpar, PBC·가속승인) — MASH/PBC 시장이 본격 개막. 3개 모두 fibrosis 또는 alkaline phosphatase 대리 지표 기반 가속승인.
      </div>
      <div class="insight-card">
        <strong>④ Dermatology 풍작 (6개)</strong>
        Zelsuvmi(molluscum), Letybo(미간주름), Sofdra(다한증), Leqselvi(원형탈모), Nemluvio(결절성양진), Ebglyss(아토피) — 피부과 영역에서 다양한 기전의 신약이 한 해에 6개 승인. IL-31·JAK 경로 주목.
      </div>
      <div class="insight-card">
        <strong>⑤ Accelerated Approval 14% (7/50)</strong>
        Bizengri, Imdelltra, Iqirvo, Livdelzi, Ojemda, Rezdiffra, Ziihera — FDA 공식 7개 가속승인. 주로 희귀암·대리지표 기반. Rezdiffra(MASH 최초 치료제)도 포함. Nemluvio·Niktimvo·Itovebi·Revuforj는 가속승인 아님.
      </div>
      <div class="insight-card">
        <strong>⑥ Resubmission 5개 — 포기하지 않은 약들</strong>
        Vafseo(빈혈 치료), Letybo(보툴리눔), Ebglyss(아토피), Vyloy(위암), Rapiblyk(빈맥) — CRL 후 재신청으로 승인. 특히 Vyloy(zolbetuximab)는 CLDN18.2 표적 최초 약물로 새로운 바이오마커 영역 개척.
      </div>
    </div>
  </div>

  <div class="footer">
    FDA 2024 Novel Drug Approvals Analysis &nbsp;|&nbsp; Content as of 2026-07-01<br>
    <a href="FDA Novel Drug Approvals 2024 Dashboard.html">← 2024 대시보드로 돌아가기</a>
  </div>

</div>
</body>
</html>"""

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "FDA 2024 Novel Drugs - TA and Company Analysis.html")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html)

print(f"Analysis saved to: {output_path}")

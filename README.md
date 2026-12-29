# FDA Novel Drug Approvals Dashboards (2021–2026)

## 👉 [대시보드 바로 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/)

아래 링크를 클릭하면 표가 웹페이지로 바로 열립니다. (저장소의 `.html` 파일을 직접 클릭하면 소스 코드가 보이므로, 아래 링크를 이용하세요.)

| 연도 | 건수 | 승인 목록 | 치료영역·회사 분석 |
|---|---|---|---|
| 2021 | 50 | [대시보드 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%20Novel%20Drug%20Approvals%202021%20Dashboard.html) | [분석 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%202021%20Novel%20Drugs%20-%20TA%20and%20Company%20Analysis.html) |
| 2022 | 37 | [대시보드 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%20Novel%20Drug%20Approvals%202022%20Dashboard.html) | [분석 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%202022%20Novel%20Drugs%20-%20TA%20and%20Company%20Analysis.html) |
| 2023 | 55 | [대시보드 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%20Novel%20Drug%20Approvals%202023%20Dashboard.html) | [분석 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%202023%20Novel%20Drugs%20-%20TA%20and%20Company%20Analysis.html) |
| 2024 | 54 | [대시보드 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%20Novel%20Drug%20Approvals%202024%20Dashboard.html) | [분석 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%202024%20Novel%20Drugs%20-%20TA%20and%20Company%20Analysis.html) |
| 2025 | 46 | [대시보드 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%20Novel%20Drug%20Approvals%202025%20Dashboard.html) | [분석 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%202025%20Novel%20Drugs%20-%20TA%20and%20Company%20Analysis.html) |
| 2026 | 61 (FDA 목록 2026-12-21 기준) | [대시보드 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%20Novel%20Drug%20Approvals%202026%20Dashboard.html) | [분석 보기](https://sjheo125.github.io/fda-novel-drug-dashboard/FDA%202026%20Novel%20Drugs%20-%20TA%20and%20Company%20Analysis.html) |

---

## 프로젝트 진행 현황 (작업 기록)


## 목표
FDA "Novel Drug Approvals for {year}" 목록을 연도별(2021~2026)로 수집해, 각 약물의 Drugs@FDA 신청번호(NDA/BLA)·리뷰문서 링크까지 채운 데이터셋(xlsx)과 HTML 대시보드, 치료영역(TA)·회사유형(Big Pharma/Biotech) 분석 리포트를 유지한다.

## 파일 구조 (연도별 3종 세트 패턴)
- `FDA Novel Drug Approvals {year} Dashboard.html` — 원자료 테이블 (No/약물명/성분명/승인일/적응증/치료영역/회사/신청번호/Submission/Drugs@FDA링크/TOC리뷰링크/Note)
- `FDA {year} Novel Drugs - TA and Company Analysis.html` — 치료영역·Big Pharma vs Biotech 분석 (막대차트/교차표/insights)
- `FDA_{year}_Novel_Drugs_Dashboard.xlsx` — 원자료 엑셀 (Drugs@FDA·TOC 리뷰 링크는 셀 하이퍼링크로 저장)
- `build_{year}_dashboard.py` / `build_{year}_analysis.py` — 연도별 생성 스크립트 (2021~2025 보유, **2026은 2026-08-22 세션에 `update_2026_list.py`로 신규 작성**)

## 연도별 현재 건수 (대시보드 HTML의 행 개수 기준)
| 연도 | 건수 | 스크립트 | 비고 |
|---|---|---|---|
| 2021 | 50 | build_2021_dashboard.py / build_2021_analysis.py | |
| 2022 | 37 | build_2022_dashboard.py / build_2022_analysis.py | |
| 2023 | 55 | build_2023_dashboard.py / build_2023_analysis.py | |
| 2024 | 54 | build_2024_dashboard.py / build_2024_analysis.py | |
| 2025 | 46 | build_2025_dashboard.py / build_2025_analysis.py | |
| **2026** | **61** | **update_2026_list.py / build_2026_analysis.py** | 2026-12-29 기준, FDA 목록 "Content current as of: 12/21/2026" |


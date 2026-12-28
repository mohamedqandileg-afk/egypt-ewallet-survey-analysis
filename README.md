# Egypt Electronic Transfer Pilot Survey Analysis (n=21)

An exploratory data analysis project using **Python (`pandas` and `matplotlib`)** to examine trust and risk barriers in mobile-wallet / electronic money transfers among **21 local respondents** in Egypt.

> **Disclaimer:** This is a small, non-representative exploratory pilot survey conducted verbally in 2026 to inform an early concept-stage FinTech idea (*Wrong-Transfer Resolution Service*). No personal names or private identifiers are included.

## Key Findings (`n = 21`)

- **Small amounts only:** `12` respondents (**57.1%**) — including **5 merchants** who visit banks for large transfers (losing a full day) and **6 truck drivers** who cap transfers at `1,000–10,000 EGP`.
- **Do not use electronic transfers:** `9` respondents (**42.9%**) — citing fear of sending money to the wrong person (`3`), a past unrecovered wrong-number transfer (`1`), system freezes mid-transfer causing multi-day refund delays after filing a complaint (`2`), and unspecified reasons among truck drivers (`3`).

## Visualizations

![Overall Electronic Transfer Usage](usage_overview_chart.png)

![Usage Breakdown by Respondent Group](usage_by_group_chart.png)

## Files

- `survey_data.csv` — Anonymized dataset (`21` rows)
- `analyze_survey.py` — Python script that calculates summary statistics and generates both charts
- `usage_overview_chart.png` — Overall usage bar chart
- `usage_by_group_chart.png` — Usage stacked bar chart by group (`Individual`, `Merchant`, `Truck Driver`)

## How to Run

```bash
pip install pandas matplotlib
python analyze_survey.py
```

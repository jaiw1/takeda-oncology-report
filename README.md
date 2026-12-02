# EU oncology portfolio report (public data)

A one-page, Power BI-style web report on Fruzaqla, Iclusig, Ninlaro and Zejula using public EU data:

- **EMA** medicines dataset (centrally authorised medicines JSON report): EU marketing-authorisation holder, status, dates and flags; plus the EU oncology (ATC L01) approval landscape
- **Eurostat** `hlth_cd_asdr2`: age-standardised death rates by country for each product's indication (2013–2023)

Slicers for product, country and year; cards driven by the DAX measure set; every visual annotated with the decision it supports.

Live page: https://jaiw1.github.io/takeda-oncology-report/

Rebuild: download the EMA JSON report (https://www.ema.europa.eu/en/documents/report/medicines-output-medicines_json-report_en.json) and the Eurostat API extracts, then `python build_data.py <ema.json> <asdr_T.json> <asdr_F.json> data.json` and inject `data.json` into `template.html`.

Public data only. Not Takeda internal data; not medical advice.

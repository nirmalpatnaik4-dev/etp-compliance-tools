# ETP Compliance Tools

Free, open-source tools for small contract crews in India who prepare statutory
labour-compliance registers and ETP (Effluent Treatment Plant) reporting formats.

These tools were built for real compliance work with a small contract crew at a
steel plant in Chhattisgarh, India. Small contractor teams usually prepare
these registers by hand, which leads to calculation errors and audit
rejections. This project automates the repetitive parts so any small crew can
use it free of cost.

## What is included

- `register_builder.py` — reads a simple CSV of worker attendance and wages,
  computes payable days, and generates a Muster Roll summary and a Wages
  Register as Excel files.
- `etp_reminder.py` — a small helper that prints the 2-hourly ETP reading
  report reminder text with the current time, for use in plant reporting
  routines.
- `sample_data.csv` — dummy sample data (no real worker data) to try the
  register builder.

## Quick start

```bash
pip install openpyxl
python3 register_builder.py --input sample_data.csv --month 2026-12 --out-dir out
python3 etp_reminder.py
```

## Input format (sample_data.csv)

| column | meaning |
| --- | --- |
| name | worker name (use your own crew list) |
| present_days | days marked Present |
| half_days | half days (each counts as 0.5 payable day) |
| weekly_offs | weekly off days in the month |
| monthly_wage | monthly wage in INR for a full month |
| days_in_month | total days in the month (e.g. 30 or 31) |

Payable days = present_days + (half_days × 0.5). Weekly offs are reported
separately and are not added to payable days unless your contract pays for
them — adjust `register_builder.py` to your site's rule.

## Hindi summary / हिंदी सारांश

Ye tools chhoti contract teams ke liye hain jo Muster Roll, Wages Register
jaise kanooni registers haath se banati hain. CSV me haziri aur tankhwah
bharo, script payable din aur wages ka hisaab karke Excel register bana
deti hai. Saath me ETP ki 2-ghante wali reading report ka reminder helper
bhi hai. Sab kuch muft aur open-source hai.

## License

MIT — see `LICENSE`. Use it freely, including commercially.

## Maintainer

Nirmal Patnayak, Raigarh, Chhattisgarh, India — plant operator and builder of
automation tools for contract workers' compliance work.

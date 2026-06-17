# workplace-automation-toolkit

Eliminate the end-of-week scramble: automatically create structured daily notes and compile them into a ready-to-send weekly report.

## Features

- **Zero-friction daily notes** — one command creates today's note with a pre-filled template; re-running never overwrites existing work
- **Automatic weekly report** — scans the current week's daily reports, deduplicates bullet points across days, and writes a formatted summary in one shot
- **Smart section handling** — omits empty sections (e.g. no issues this week) rather than leaving placeholders
- **Windows launcher** — `start.bat` creates today's note and opens it immediately; shows a clear error if Python is missing
- **No dependencies** — standard library only

## Usage

**Create today's note**
```bash
python create_daily_note.py
```
Creates `notes/YYYY-MM-DD.txt` with sections for today's work, blockers, and tomorrow's plan. Safe to run multiple times.

**Generate this week's report**
```bash
python weekly_report.py
```
Reads `日報存档/YYYY-MM-DD_日報.md` for each day Mon–Fri, merges them, and writes `日報存档/週報_YYYY-MM-DD.md`. Prints the full report to stdout.

Expected daily report format:
```
【本日実施内容】
・...

【進捗状況】
・...

【課題・問題点】
・...

【明日の予定】
・...
```

**One-click launcher (Windows)**

Double-click `start.bat` — creates today's note and opens it. The window stays open so you can see the result.

## Setup

```bash
git clone https://github.com/wanjiaming473-cpu/workplace-automation-toolkit
cd workplace-automation-toolkit
python create_daily_note.py
```

Requires Python 3.8+. No packages to install.

## Roadmap

- **Anomaly detection** — warn when a note file exists but key sections are blank, so nothing slips through at end of day
- **Work pattern analytics** — parse bullet points across all daily reports to surface time distribution by work type (investigation, documentation, meetings, etc.)

## License

MIT

# workplace-automation-toolkit

A personal collection of lightweight Python scripts for automating daily workplace routines — writing notes and generating weekly reports without manual copy-paste.

## Tools

### `create_daily_note.py` — Daily Note Creator
Creates a structured note file for today under the `notes/` folder.

- File name: `YYYY-MM-DD.txt`
- Pre-filled template with sections for today's work, issues, and tomorrow's plan
- Safe to run multiple times — will not overwrite an existing file

**Usage**
```
python create_daily_note.py
```

---

### `weekly_report.py` — Weekly Report Generator
Reads daily report files (`YYYY-MM-DD_日報.md`) from the `日報存档/` folder for the current Monday–Friday, then merges them into a single weekly report.

- Extracts and deduplicates bullet points from each day
- Omits the Issues section if there are no items
- Takes next week's plan from the last available day's "Tomorrow" section
- Saves the report as `週報_YYYY-MM-DD.md` (keyed to Monday's date)

**Expected daily report format**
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

**Usage**
```
python weekly_report.py
```

---

### `start.bat` — One-Click Launcher (Windows)
Double-click to run `create_daily_note.py` and automatically open today's note file.  
Gives a clear error message if Python is not installed.

## Requirements

- Python 3.8+
- Windows (for `start.bat`; the Python scripts work on any OS)

## Setup

```
git clone https://github.com/<your-username>/workplace-automation-toolkit
cd workplace-automation-toolkit
```

No external dependencies — standard library only.

## Folder Structure

```
workplace-automation-toolkit/
├── create_daily_note.py   # daily note creator
├── weekly_report.py       # weekly report generator
├── start.bat              # Windows launcher
├── notes/                 # auto-created; stores daily notes (.txt)
└── 日報存档/               # daily reports read by weekly_report.py
```

## License

MIT

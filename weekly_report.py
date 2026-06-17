import os
import re
import sys
from datetime import date, timedelta

sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORT_DIR = os.path.join(BASE_DIR, "日報存档")

SECTION_MAP = {
    "本日実施内容": "content",
    "進捗状況":     "progress",
    "課題・問題点": "issues",
    "明日の予定":   "next",
}

def parse_daily(filepath):
    sections = {"content": [], "progress": [], "issues": [], "next": []}
    current = None
    with open(filepath, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            m = re.match(r"【(.+?)】", line)
            if m:
                current = SECTION_MAP.get(m.group(1))
            elif current and line.startswith("・"):
                sections[current].append(line)
    return sections

def dedupe(items):
    seen, out = set(), []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

def main():
    if not os.path.isdir(REPORT_DIR):
        print(f"[ERROR] フォルダが見つかりません: {REPORT_DIR}")
        sys.exit(1)

    today   = date.today()
    monday  = today - timedelta(days=today.weekday())
    friday  = monday + timedelta(days=4)

    all_content, all_progress, all_issues = [], [], []
    last_next = []
    loaded = []

    for offset in range(5):
        day  = monday + timedelta(days=offset)
        path = os.path.join(REPORT_DIR, f"{day.strftime('%Y-%m-%d')}_日報.md")
        if not os.path.exists(path):
            continue
        s = parse_daily(path)
        all_content.extend(s["content"])
        all_progress.extend(s["progress"])
        all_issues.extend(s["issues"])
        if s["next"]:
            last_next = s["next"]
        loaded.append(day.strftime("%m/%d(%a)"))

    if not loaded:
        print("この週の日報ファイルが見つかりませんでした。")
        sys.exit(0)

    all_content  = dedupe(all_content)
    all_progress = dedupe(all_progress)
    all_issues   = dedupe(all_issues)

    w_start = monday.strftime("%Y/%m/%d")
    w_end   = friday.strftime("%Y/%m/%d")

    parts = [f"=== 週報 {w_start} - {w_end} ===", ""]

    parts.append("【今週の主な実施内容】")
    parts.extend(all_content if all_content else ["・（記録なし）"])
    parts.append("")

    parts.append("【今週の進捗】")
    parts.extend(all_progress if all_progress else ["・（記録なし）"])
    parts.append("")

    if all_issues:
        parts.append("【課題・問題点】")
        parts.extend(all_issues)
        parts.append("")

    parts.append("【来週の予定】")
    parts.extend(last_next if last_next else ["・（記録なし）"])

    report = "\n".join(parts)

    out_name = f"週報_{monday.strftime('%Y-%m-%d')}.md"
    out_path = os.path.join(REPORT_DIR, out_name)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(report)

    print(report)
    print()
    print(f"読み込み: {', '.join(loaded)}")
    print(f"保存先  : {out_path}")

if __name__ == "__main__":
    main()

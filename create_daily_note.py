import os
import sys
from datetime import date

sys.stdout.reconfigure(encoding="utf-8")

NOTES_DIR = "notes"
TODAY = date.today().strftime("%Y-%m-%d")
FILENAME = f"{TODAY}.txt"
FILEPATH = os.path.join(NOTES_DIR, FILENAME)

TEMPLATE = f"""日期：{TODAY}
============================================================

【今日工作内容】


【遇到的问题】


【明日计划】


============================================================
"""

os.makedirs(NOTES_DIR, exist_ok=True)

if os.path.exists(FILEPATH):
    print(f"今天的笔记文件已存在：{FILEPATH}")
else:
    with open(FILEPATH, "w", encoding="utf-8") as f:
        f.write(TEMPLATE)
    print(f"已创建今天的笔记文件：{FILEPATH}")

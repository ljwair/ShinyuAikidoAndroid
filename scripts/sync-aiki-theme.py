#!/usr/bin/env python3
import json
import urllib.request
from pathlib import Path

URL = "https://shinyu-aiki-theme.shinyu-leadership.workers.dev/theme.json"
OUTPUT = Path("app-content/aiki-theme.json")

def main():
    request = urllib.request.Request(URL, headers={"Accept": "application/json", "User-Agent": "ShinyuThemeSync/2.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        theme = json.load(response)
    keys = ("title", "focus", "practicePrompt", "pageUrl", "updated")
    if any(not isinstance(theme.get(k), str) or not theme[k].strip() for k in keys):
        raise RuntimeError("Incomplete theme data")
    result = {k: theme[k] for k in keys}
    for k in ("image", "kanji", "subtitle", "date"):
        if k in theme:
            result[k] = theme[k]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()

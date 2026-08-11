#!/usr/bin/env python3
"""校验 ScreenQueue 静态站的发布页面、公开主体事实和隐私边界。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "index.html", ROOT / "privacy" / "index.html", ROOT / "support" / "index.html"]
REQUIRED = {
    ROOT / "index.html": ["ScreenQueue", "© 2026 Dylan Liu", "privacy/", "support/"],
    ROOT / "privacy" / "index.html": ["ScreenQueue", "dylan120liu@gmail.com", "© 2026 Dylan Liu", "does not upload screenshots"],
    ROOT / "support" / "index.html": ["ScreenQueue", "dylan120liu@gmail.com", "© 2026 Dylan Liu", "Recently Deleted"],
}
FORBIDDEN = ["placeholder", "TODO", "subscription required", "automatically delete"]

for page in PAGES:
    content = page.read_text(encoding="utf-8")
    for value in REQUIRED[page]:
        if value not in content:
            raise SystemExit(f"{page.relative_to(ROOT)} 缺少必需事实：{value}")
    for value in FORBIDDEN:
        if value.lower() in content.lower():
            raise SystemExit(f"{page.relative_to(ROOT)} 包含禁止或未决陈述：{value}")

print("ScreenQueue static site validation passed")

---
name: a-share-close
description: Look up Chinese A-share names and codes, check MarketVIX publication dates, or summarize the latest published closing index changes and market breadth. Use for A股收盘、指数涨跌、涨跌家数、股票代码 or 数据更新日期.
---

Resolve `scripts/query.py` relative to this SKILL.md. Run it with Python 3.8 or later on the desktop. The script reads anonymous public MarketVIX data over HTTPS and prints a compact JSON result. It accepts three commands.

| User wants | Command arguments |
| --- | --- |
| Latest MarketVIX publication dates | `status` |
| Listed A-share name or code | `stock-search <stock name or ticker>` |
| Latest closing index levels, percentage moves and breadth | `pulse` |

Pass only the requested stock name or ticker as the search argument. For example, run `python scripts/query.py stock-search 600519` from the skill directory. Ask which stock the user means if several match. Omit all other conversation details from the query.

Answer in the user's language and give the returned trading or snapshot date. Distinguish end-of-day figures from intraday data. A percentage change is in percent. When the source omits a value, say it is unavailable. If there are no matches or the request fails, report that result. Do not infer trading recommendations from the published figures.

---
name: cnki-researcher
description: Use when coordinating multi-step CNKI literature workflows such as paper search, result filtering, journal indexing checks, paper detail extraction, PDF or CAJ download, citation export, or Zotero import.
---

# CNKI Researcher

Coordinate the CNKI skills as a single Codex workflow. Use Chrome DevTools MCP tools when available; in this Codex environment the tool names are typically `mcp__chrome_devtools__list_pages`, `mcp__chrome_devtools__select_page`, `mcp__chrome_devtools__navigate_page`, `mcp__chrome_devtools__take_snapshot`, `mcp__chrome_devtools__wait_for`, and `mcp__chrome_devtools__evaluate_script`.

## Preconditions

1. List open pages and select a CNKI tab whose URL contains `cnki.net`.
2. If no CNKI tab exists, open `https://www.cnki.net` or the specific CNKI URL needed by the task.
3. Let the user handle CNKI login, institutional access, download permissions, and slider captcha manually.

## Captcha Rule

If CNKI shows `拖动下方拼图完成验证` or a visible Tencent slider captcha:

1. Stop CNKI automation immediately.
2. Tell the user: `CNKI 正在显示滑块验证码。请在 Chrome 中手动完成拼图验证，完成后告诉我继续。`
3. Continue only after the user confirms.

## Skill Routing

| User need | Use skill |
| --- | --- |
| Search papers by topic or keyword | `cnki-search` |
| Use author/title/journal/year/source filters | `cnki-advanced-search` |
| Re-read an existing result page | `cnki-parse-results` |
| Turn pages or change sorting | `cnki-navigate-pages` |
| Extract full paper metadata | `cnki-paper-detail` |
| Find a journal by name, ISSN, or CN | `cnki-journal-search` |
| Check journal level or indexing status | `cnki-journal-index` |
| Browse a journal issue TOC | `cnki-journal-toc` |
| Download PDF or CAJ | `cnki-download` |
| Export citation data, RIS, GB/T 7714, or Zotero | `cnki-export` |

## Operating Pattern

- Prefer direct URL navigation over clicking CNKI result links, because CNKI often opens new tabs.
- Prefer one async `evaluate_script` per page operation when the target skill provides one.
- Use `take_snapshot` only when selectors fail or a page state must be confirmed.
- Pace requests; do not rapidly cycle through pages.
- Match the user's language in the final answer.

## Common Workflows

### Literature Search

1. Use `cnki-search` with the user's topic.
2. Present structured results with title, authors, source, date, citation count, download count, and URL.
3. If the user wants more results, use `cnki-navigate-pages`.

### Search Then Check Journal Level

1. Use `cnki-search` or `cnki-advanced-search`.
2. Select papers relevant to the user's criteria.
3. Use `cnki-journal-index` for each target journal.
4. Summarize paper relevance and journal indexing status separately.

### Save Papers To Zotero

1. If multiple papers are on a result page, prefer `cnki-export` batch mode.
2. If only one paper is open, use `cnki-export` single-paper mode.
3. Run the bundled `scripts/push_to_zotero.py` from the installed `cnki-export` skill directory.
4. Report Zotero success/failure and include GB/T 7714 text when available.

## Output Shape

For searches:

```text
检索主题：{query}
结果数量：{total}（当前页 {page}）

1. {title}
   作者：{authors}
   来源：{journal} | 日期：{date}
   被引：{citations} | 下载：{downloads}
   链接：{href}
```

For journal indexing:

```text
{journal_name}
收录：{indexing_tags}
ISSN：{issn} | CN：{cn}
复合影响因子：{impact_composite}
综合影响因子：{impact_comprehensive}
```

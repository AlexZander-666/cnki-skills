# CNKI Skills for Codex

Codex personal skills for working with [CNKI / 中国知网](https://www.cnki.net) through Chrome DevTools MCP. They cover paper search, advanced filtering, result parsing, journal lookup, indexing checks, journal issue tables of contents, PDF/CAJ download, citation export, and Zotero import.

## Requirements

- Codex with personal skills enabled.
- Chrome DevTools MCP tools exposed to Codex. In this environment the tool namespace is `mcp__chrome_devtools__...`.
- Chrome with access to CNKI. The user must handle login, institutional access, download permissions, and slider captchas manually.
- Python 3 and Zotero Desktop are optional, only needed for `cnki-export` Zotero import.

## Install

PowerShell:

```powershell
$repo = "C:\path\to\cnki-skills"
$skills = "$env:USERPROFILE\.codex\skills"
New-Item -ItemType Directory -Force $skills | Out-Null
Copy-Item "$repo\skills\*" $skills -Recurse -Force
```

This installs each skill as `~/.codex/skills/<skill-name>/SKILL.md`, which is the Codex personal skill layout.

## Skills

| Skill | Use |
| --- | --- |
| `cnki-researcher` | Coordinate multi-step CNKI research workflows |
| `cnki-search` | Search papers by keyword or topic |
| `cnki-advanced-search` | Search with author, title, journal, year, and source-category filters |
| `cnki-parse-results` | Parse the current CNKI search results page |
| `cnki-navigate-pages` | Turn result pages or change sorting |
| `cnki-paper-detail` | Extract abstract, authors, keywords, funding, and classification |
| `cnki-journal-search` | Find journals by name, ISSN, CN, or sponsor |
| `cnki-journal-index` | Check 北大核心, CSSCI, CSCD, SCI, EI, impact factors, and journal level |
| `cnki-journal-toc` | Browse a journal year/issue table of contents |
| `cnki-download` | Download PDF or CAJ after the user logs in |
| `cnki-export` | Export RIS, GB/T 7714 citation text, or push metadata to Zotero |

## Example Prompts

```text
Use $cnki-researcher to search CNKI for papers about industrial software testing, then check the journal level for the top results.
Use $cnki-search to find papers about transfer robustness evaluation.
Use $cnki-journal-index to check whether 计算机学报 is indexed by 北大核心, CSCD, SCI, or EI.
Use $cnki-export to export the current CNKI paper to Zotero and give me a GB/T 7714 citation.
```

## Chrome DevTools Notes

The skills are written for direct DOM extraction with `evaluate_script`, not screenshots or OCR. If your Codex MCP server exposes Chrome tools under a different namespace, adapt the tool names in the instructions or mentally map them to the available tools.

When CNKI shows `拖动下方拼图完成验证`, automation must stop and the user must solve the slider captcha manually in Chrome.

## Zotero Export

`cnki-export` includes:

```text
skills/cnki-export/scripts/push_to_zotero.py
```

Run it from the installed `cnki-export` skill directory with a JSON export file:

```powershell
python "$env:USERPROFILE\.codex\skills\cnki-export\scripts\push_to_zotero.py" .\papers.json
```

List the currently selected Zotero collection:

```powershell
python "$env:USERPROFILE\.codex\skills\cnki-export\scripts\push_to_zotero.py" --list
```

## Validate

From the repository root:

```powershell
python .\scripts\validate_codex_skill_pack.py
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .\skills\cnki-search
```

## License

MIT

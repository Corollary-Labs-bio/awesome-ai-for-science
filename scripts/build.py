#!/usr/bin/env python3
"""Rebuild this list from Corollary's public catalogue.

    python3 scripts/build.py

Reads three public, keyless sources and writes every Markdown and data file
in this repository:

  https://corollary-labs.com/llms.txt        one line per catalogue entry
  https://corollary-labs.com/llms-full.txt   the developer of each model
  https://corollary-labs.com/mcp             which entries belong to which task

Standard library only. Nothing here is edited by hand: change the catalogue
(or this script) and run it again.
"""

from __future__ import annotations

import csv
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

SITE = "https://corollary-labs.com"
ROOT = Path(__file__).resolve().parent.parent
UA = "awesome-ai-for-science-build (+https://github.com/Corollary-Labs-bio/awesome-ai-for-science)"

COMMERCIAL = {
    "commercial use permitted": ("permitted", "✅ Permitted"),
    "check licence before commercial use": ("check", "⚠️ Check the licence"),
    "non-commercial use only": ("non-commercial", "🚫 Non-commercial only"),
}
UNSTATED = ("unstated", "—")


def fetch(url: str, body: dict | None = None, tries: int = 4) -> str:
    headers = {"User-Agent": UA}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers |= {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=120) as res:
                return res.read().decode("utf-8")
        except urllib.error.HTTPError as err:
            if err.code not in (429, 500, 502, 503, 504) or attempt == tries - 1:
                raise
            time.sleep(float(err.headers.get("Retry-After") or 5 * (attempt + 1)))
        except (urllib.error.URLError, TimeoutError):
            if attempt == tries - 1:
                raise
            time.sleep(5 * (attempt + 1))
    raise RuntimeError("unreachable")


def mcp(tool: str, arguments: dict) -> dict:
    """One call to the public MCP server; returns the tool's structured result."""
    raw = fetch(f"{SITE}/mcp", {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": arguments}})
    if raw.lstrip().startswith("event:") or raw.lstrip().startswith("data:"):
        raw = next(line[5:] for line in raw.splitlines() if line.startswith("data:"))
    answer = json.loads(raw)
    if "error" in answer:
        raise RuntimeError(f"MCP {tool}: {answer['error']}")
    return answer["result"]["structuredContent"]


# --------------------------------------------------------------------------- parsing

ENTRY = re.compile(r"^- \[(?P<name>.+?)\]\((?P<url>https://corollary-labs\.com/[^)\s]+)\): (?P<rest>.*)$")


def sections(text: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    current = None
    for line in text.splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
            out[current] = []
        elif current is not None:
            out[current].append(line)
    return out


def section(all_sections: dict[str, list[str]], prefix: str) -> list[str]:
    for title, lines in all_sections.items():
        if title.startswith(prefix):
            return lines
    raise SystemExit(f"llms.txt has no section starting with {prefix!r}; its layout changed")


def trailing_parenthetical(rest: str) -> tuple[str, str | None]:
    """Split "summary. (licence, commercial; availability)" at the last balanced bracket."""
    rest = rest.rstrip()
    if not rest.endswith(")"):
        return rest, None
    depth = 0
    for i in range(len(rest) - 1, -1, -1):
        if rest[i] == ")":
            depth += 1
        elif rest[i] == "(":
            depth -= 1
            if depth == 0:
                return rest[:i].rstrip(), rest[i + 1 : -1]
    return rest, None


def parse_models(lines: list[str]) -> list[dict]:
    models = []
    for line in lines:
        m = ENTRY.match(line)
        if not m:
            continue
        summary, note = trailing_parenthetical(m["rest"])
        licence, commercial, availability = None, UNSTATED[0], None
        if note:
            head, _, tail = note.rpartition("; ")
            availability = tail
            if head:
                for phrase, (key, _label) in COMMERCIAL.items():
                    if head.endswith(", " + phrase):
                        licence, commercial = head[: -len(phrase) - 2], key
                        break
                else:
                    licence = head
        if availability not in ("runs online", "listed, not yet runnable"):
            raise SystemExit(f"Unreadable model line, llms.txt changed its wording: {line[:160]}")
        models.append(
            {
                "id": m["url"].split("/models/", 1)[1],
                "name": m["name"],
                "url": m["url"],
                "summary": summary,
                "developer": None,
                "licence": tidy_licence(licence),
                "commercial_use": commercial,
                "runs_online": availability == "runs online",
                "tasks": [],
            }
        )
    return models


def parse_plain(lines: list[str], kind: str) -> list[dict]:
    out = []
    for line in lines:
        m = ENTRY.match(line)
        if m:
            out.append({"id": m["url"].split(f"/{kind}/", 1)[1], "name": m["name"], "url": m["url"], "summary": m["rest"].strip()})
    return out


def developers(full: str) -> dict[str, str]:
    """URL → developer, from the "URL:" / "Developer:" pair that opens each write-up."""
    found: dict[str, str] = {}
    url = None
    for line in full.splitlines():
        if line.startswith("URL: "):
            url = line[5:].strip()
        elif line.startswith("Developer: ") and url:
            found[url] = line[11:].strip()
        elif line.startswith("## "):
            url = None
    return found


# --------------------------------------------------------------------------- writing


SPDX = {
    "apache-2.0": "Apache-2.0", "mit": "MIT", "cc-by-4.0": "CC BY 4.0", "cc-by-nc-4.0": "CC BY-NC 4.0", "cc-by-nc-sa-4.0": "CC BY-NC-SA 4.0",
    "cc-by-sa-4.0": "CC BY-SA 4.0", "cc-by-nc-nd-4.0": "CC BY-NC-ND 4.0", "cc0-1.0": "CC0 1.0", "bsd-3-clause": "BSD-3-Clause", "bsd-2-clause": "BSD-2-Clause",
    "gpl-3.0": "GPL-3.0", "agpl-3.0": "AGPL-3.0", "lgpl-3.0": "LGPL-3.0", "lgpl-2.1": "LGPL-2.1", "openrail": "OpenRAIL", "other": "See model card",
}


def tidy_licence(licence: str | None) -> str | None:
    """Hub licence tags arrive lower-case ("apache-2.0"); write them the way people do."""
    return SPDX.get(licence, licence) if licence else licence


def cell(text: str | None) -> str:
    return (text or "—").replace("|", "\\|").replace("\n", " ")


def commercial_label(key: str) -> str:
    for k, label in COMMERCIAL.values():
        if k == key:
            return label
    return UNSTATED[1]


def model_table(models: list[dict], run_column: bool) -> str:
    head = "| Model | By | What it does | Licence | Commercial use |" + (" Runs online |" if run_column else "")
    rule = "|---|---|---|---|---|" + ("---|" if run_column else "")
    rows = [
        f"| [**{cell(m['name'])}**]({m['url']}) | {cell(m['developer'])} | {cell(m['summary'])} | {cell(m['licence'])} | {commercial_label(m['commercial_use'])} |"
        + ((" ▶ |" if m["runs_online"] else "  |") if run_column else "")
        for m in models
    ]
    return "\n".join([head, rule, *rows])


def plain_table(items: list[dict], label: str) -> str:
    rows = [f"| [**{cell(i['name'])}**]({i['url']}) | {cell(i['summary'])} |" for i in items]
    return "\n".join([f"| {label} | What it is |", "|---|---|", *rows])


def anchor(title: str) -> str:
    return re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")


FOOT = f"""---

Built from [Corollary's public catalogue]({SITE}/catalog) by [`scripts/build.py`](scripts/build.py). Licence notes are a reading aid, not legal advice: read the model's own licence before you rely on it."""


def main() -> None:
    llms = fetch(f"{SITE}/llms.txt")
    index = sections(llms)
    # Some listed databases are described but not wired; the catalogue states how many are queried live.
    stated = re.search(r"([\d,]+) scientific databases queried live", llms)
    if not stated:
        raise SystemExit("llms.txt no longer states how many databases are queried live.")
    live_databases = int(stated.group(1).replace(",", ""))
    models = parse_models(section(index, "AI models"))
    programs = parse_plain(section(index, "Bioinformatics programs"), "tools")
    databases = parse_plain(section(index, "Scientific databases"), "databases")
    pipelines = parse_plain(section(index, "nf-core pipelines"), "pipelines")
    datasets = parse_plain(section(index, "Datasets"), "datasets")
    for name, items, floor in (("models", models, 100), ("programs", programs, 10), ("databases", databases, 20), ("pipelines", pipelines, 20), ("datasets", datasets, 20)):
        if len(items) < floor:
            raise SystemExit(f"Only {len(items)} {name} parsed; refusing to overwrite the list with a broken read.")

    devs = developers(fetch(f"{SITE}/llms-full.txt"))
    by_url = {m["url"]: m for m in models}
    for m in models:
        m["developer"] = devs.get(m["url"])

    tasks = []
    for cat in mcp("list_scientific_ai_tasks", {})["categories"]:
        # The page's slug is the one form the server resolves exactly; a
        # free-text name can land on a neighbouring task, so check the answer.
        answer = mcp("compare_scientific_ai_for_task", {"task": cat["url"].rsplit("/", 1)[1]})
        if answer["url"] != cat["url"]:
            raise SystemExit(f"Asked for {cat['url']} and was given {answer['url']}; not writing a list with the wrong members.")
        members = answer["members"]
        tasks.append({"name": cat["name"], "kind": cat["kind"], "url": cat["url"], "members": [x["url"] for x in members]})
        for x in members:
            if x["url"] in by_url:
                by_url[x["url"]]["tasks"].append(cat["name"])
        time.sleep(0.5)

    runnable = [m for m in models if m["runs_online"]]
    program_by_url = {p["url"]: p for p in programs}
    today = date.today().isoformat()

    # ---- data
    data = ROOT / "data"
    data.mkdir(exist_ok=True)
    (data / "models.json").write_text(json.dumps(models, indent=2, ensure_ascii=False) + "\n")
    with (data / "models.csv").open("w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["id", "name", "developer", "summary", "licence", "commercial_use", "runs_online", "tasks", "url"])
        for m in models:
            w.writerow([m["id"], m["name"], m["developer"] or "", m["summary"], m["licence"] or "", m["commercial_use"], "yes" if m["runs_online"] else "no", "; ".join(m["tasks"]), m["url"]])
    for name, items in (("programs", programs), ("databases", databases), ("pipelines", pipelines), ("datasets", datasets)):
        (data / f"{name}.json").write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n")
    (data / "tasks.json").write_text(json.dumps(tasks, indent=2, ensure_ascii=False) + "\n")

    # ---- the full lists
    az = sorted(models, key=lambda m: m["name"].lower())
    (ROOT / "models.md").write_text(
        f"# All {len(models)} models, A–Z\n\n"
        f"Every open scientific AI model in the catalogue. ▶ marks the {len(runnable)} that run online on Corollary, from the model's page or through the research agent, with no GPU and nothing to install. "
        f"The same table as data: [`data/models.csv`](data/models.csv), [`data/models.json`](data/models.json).\n\n"
        f"{model_table(az, run_column=True)}\n\n{FOOT}\n"
    )
    permitted = sorted((m for m in models if m["commercial_use"] == "permitted"), key=lambda m: (not m["runs_online"], m["name"].lower()))
    restricted = sorted((m for m in models if m["commercial_use"] == "non-commercial"), key=lambda m: m["name"].lower())
    (ROOT / "commercial-use.md").write_text(
        f"# Which open scientific AI models allow commercial use?\n\n"
        f"Of the {len(models)} models in the catalogue, {len(permitted)} carry a licence that permits commercial use, "
        f"{sum(m['commercial_use'] == 'check' for m in models)} need the licence read first (custom terms, mixed code and weight licences, or a gate), "
        f"{len(restricted)} are non-commercial only, and {sum(m['commercial_use'] == 'unstated' for m in models)} have no licence note yet.\n\n"
        f"> This is a reading aid, not legal advice. A licence can differ between a model's code, its weights and the data it was trained on. Read the model's own licence, linked from its page, before you rely on it.\n\n"
        f"## Commercial use permitted ({len(permitted)})\n\nThe ones that run online come first.\n\n{model_table(permitted, run_column=True)}\n\n"
        + (f"## Non-commercial only ({len(restricted)})\n\n{model_table(restricted, run_column=True)}\n\n" if restricted else "")
        + f"For the rest, see the Commercial use column in [models.md](models.md).\n\n{FOOT}\n"
    )
    (ROOT / "programs.md").write_text(
        f"# {len(programs)} bioinformatics programs\n\nInstalled and run for you by Corollary's research agent: ask in plain language and it runs the program on a machine of its own. Each page says what the program does and how it is used.\n\n{plain_table(programs, 'Program')}\n\n{FOOT}\n"
    )
    (ROOT / "databases.md").write_text(
        f"# {len(databases)} scientific databases\n\nPublic scientific databases in the catalogue. Corollary's research agent queries {live_databases} of them live, with no API key of your own; each page says what the database holds and whether it can be queried.\n\n{plain_table(databases, 'Database')}\n\n{FOOT}\n"
    )
    (ROOT / "pipelines.md").write_text(
        f"# {len(pipelines)} nf-core pipelines\n\n[nf-core](https://nf-co.re) pipelines Corollary's research agent can run for you on a single machine, with no cluster to configure.\n\n{plain_table(pipelines, 'Pipeline')}\n\n{FOOT}\n"
    )
    (ROOT / "datasets.md").write_text(
        f"# {len(datasets)} scientific datasets\n\nOpen datasets whose rows, schema and statistics you can browse in the browser.\n\n{plain_table(datasets, 'Dataset')}\n\n{FOOT}\n"
    )

    # ---- README
    parts: list[str] = []
    toc: list[str] = []
    for t in tasks:
        if t["kind"] == "model":
            members = [by_url[u] for u in t["members"] if u in by_url]
            shown = [m for m in members if m["runs_online"]]
            if not shown:
                continue
            title = t["name"]
            more = len(members) - len(shown)
            body = model_table(shown, run_column=False)
            tail = f"[Compare all {len(members)} and how to choose between them →]({t['url']})" if more else f"[How to choose between them →]({t['url']})"
            intro = f"{len(shown)} run online" + (f"; {more} more are listed for reference on the comparison page." if more else ".")
        else:
            shown = [program_by_url.get(u) or by_url.get(u) for u in t["members"]]
            shown = [x for x in shown if x and x.get("runs_online", True)]
            if not shown:
                continue
            title = t["name"]
            body = plain_table(shown, "Program")
            tail = f"[How to choose between them →]({t['url']})"
            intro = f"{len(shown)} programs and tools the research agent runs for you."
        toc.append(f"- [{title}](#{anchor(title)})")
        parts.append(f"### {title}\n\n{intro}\n\n{body}\n\n{tail}\n")

    ungrouped = sum(1 for m in runnable if not m["tasks"])
    readme = f"""# Awesome AI for Science

Open AI models for biology, chemistry and the physical sciences: what each one does, what its licence allows, and where you can run it without a GPU.

This is the public catalogue behind [Corollary]({SITE}/?utm_source=github&utm_medium=awesome-list), an AI research agent for scientific discovery, as a list you can read, search and fork. It is rebuilt from the catalogue every week, so it does not drift.

**{len(models)}** models ({len(runnable)} run online) · **{len(programs)}** bioinformatics programs · **{len(databases)}** databases ({live_databases} queried live) · **{len(pipelines)}** nf-core pipelines · **{len(datasets)}** datasets · updated {today}

## How to read it

- Every name links to a page that explains the model: how it works, what it is good and bad at, how to cite it, and its licence.
- The models in the tables below **run online**: press Run on the page, call the [API]({SITE}/developers), or ask the [research agent]({SITE}/agent) and it runs them for you. No GPU, nothing to install.
- **Commercial use** is our reading of the licence: ✅ permitted, ⚠️ check the licence (custom terms, or code and weights licensed differently), 🚫 non-commercial only. It is a reading aid, not legal advice.

## Contents

**Models that run online, by task**

{chr(10).join(toc)}

**The full lists**

- [All {len(models)} models, A–Z](models.md), including the ones listed for reference
- [Which models allow commercial use?](commercial-use.md)
- [{len(programs)} bioinformatics programs](programs.md)
- [{len(databases)} scientific databases](databases.md)
- [{len(pipelines)} nf-core pipelines](pipelines.md)
- [{len(datasets)} datasets](datasets.md)
- [The same thing as data](#as-data): CSV and JSON

## Models that run online, by task

{chr(10).join(parts)}
{ungrouped} more models that run online sit outside these groups (property-prediction fine-tunes, time-series forecasting, mathematics and others). They are all in [models.md](models.md), marked ▶.

## As data

| File | What is in it |
|---|---|
| [`data/models.csv`](data/models.csv) · [`data/models.json`](data/models.json) | Every model: id, name, developer, one-line summary, licence, commercial use, whether it runs online, tasks, page |
| [`data/tasks.json`](data/tasks.json) | The task groups above and their members |
| [`data/programs.json`](data/programs.json) · [`data/databases.json`](data/databases.json) · [`data/pipelines.json`](data/pipelines.json) · [`data/datasets.json`](data/datasets.json) | The other lists |

```python
import pandas as pd

models = pd.read_csv("https://raw.githubusercontent.com/Corollary-Labs-bio/awesome-ai-for-science/main/data/models.csv")
models[(models.runs_online == "yes") & (models.commercial_use == "permitted")]
```

An AI assistant can read the same catalogue over the Model Context Protocol, with no key: see [corollary-mcp](https://github.com/Corollary-Labs-bio/corollary-mcp).

## Run one from code

The model id is the last part of its page URL. With an [API key]({SITE}/developers):

```bash
curl {SITE}/api/v1/models/esmfold2/runs \\
  -H "Authorization: Bearer $COROLLARY_API_KEY" \\
  -H "Content-Type: application/json" \\
  -d '{{ "inputs": {{ "sequence": "MKTAYIAKQRQISFVKSHFSRQLEERLGLIEVQ" }} }}'
```

A small Python client and command line are in [corollary-python](https://github.com/Corollary-Labs-bio/corollary-python).

## Something missing or wrong?

[Open an issue](https://github.com/Corollary-Labs-bio/awesome-ai-for-science/issues/new/choose) with the model's repository or paper, or the line that is wrong and a source for the right one. The Markdown here is generated, so a pull request that edits it by hand is overwritten at the next build: fixes go into the catalogue and arrive here from there.

## How this list is made

[`scripts/build.py`](scripts/build.py) reads three public sources, [`llms.txt`]({SITE}/llms.txt), [`llms-full.txt`]({SITE}/llms-full.txt) and the [MCP server]({SITE}/developers/docs/mcp), and writes every file here. A scheduled workflow runs it weekly. The descriptions are written from each model's own documentation and paper.

Corollary is a non-commercial research demonstrator, free to use, operated by Kernel Science SRL. It is not for clinical, diagnostic or safety-critical decisions.

## Licence

The lists and data are under [CC BY 4.0](LICENSE): use them anywhere, with a link back. The build script is under the [MIT licence](LICENSE-CODE). The models, programs, databases and datasets listed belong to their authors and keep their own licences.
"""
    (ROOT / "README.md").write_text(readme)
    print(f"{len(models)} models ({len(runnable)} run online), {len(programs)} programs, {len(databases)} databases, {len(pipelines)} pipelines, {len(datasets)} datasets, {len(tasks)} tasks", file=sys.stderr)


if __name__ == "__main__":
    main()

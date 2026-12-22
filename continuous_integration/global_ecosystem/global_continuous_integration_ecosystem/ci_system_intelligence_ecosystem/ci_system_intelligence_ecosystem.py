#!/usr/bin/env python3
"""Read-only daily technical health and public-signal research for SUPREMESETUHUB."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

LAYER_PATHS = {
    "CORE": "backend/core/global_ecosystem/global_core_ecosystem",
    "API": "backend/api/global_ecosystem/global_api_ecosystem",
    "ENGINE": "backend/engine/global_ecosystem/global_engine_ecosystem",
    "DATABASE": "backend/database/global_ecosystem/global_database_ecosystem",
    "STORAGE": "backend/storage/global_ecosystem/global_storage_ecosystem",
}
PLATFORM_PATHS = {
    "SERVER": "backend/server",
    "VPS": "backend/virtual_private_server",
    "HOSTING": "backend/hosting",
    "OPERATING_SYSTEM": "backend/operating_system",
    "CLOUD": "backend/cloud",
    "NETWORK": "backend/network",
    "WIFI": "backend/wifi",
    "VPN": "backend/virtual_private_network",
    "DNS": "backend/dns",
    "CDN": "backend/cdn",
    "DOMAIN": "backend/domain",
    "WEBSITE": "backend/website",
    "WEB_APP": "backend/web_application",
    "CMS": "backend/cms",
}
RESEARCH_FEEDS = [
    ("Bharat technology", "India artificial intelligence technology cybersecurity cloud digital infrastructure", "IN"),
    ("Bharat jobs and skills", "India jobs employment skills education workforce", "IN"),
    ("Bharat business and MSME", "India small business MSME entrepreneurship cost business", "IN"),
    ("Bharat public needs", "India healthcare affordability housing agriculture digital access public services", "IN"),
    ("Global technology", "global artificial intelligence automation cybersecurity cloud software", "US"),
    ("Global jobs and economy", "global jobs skills cost of living small business economy", "US"),
]
PROBLEM_TERMS = {
    "Jobs and income": r"job|employment|unemployment|layoff|salary|wage|income|gig worker",
    "Skills and education": r"education|school|college|skill|training|learning|student",
    "Healthcare access and cost": r"health|hospital|medical|medicine|healthcare|insurance",
    "Affordability and housing": r"price|inflation|cost of living|rent|housing|afford|debt",
    "Small-business friction": r"small business|msme|startup|merchant|entrepreneur|business loan",
    "Agriculture and livelihoods": r"farmer|agriculture|crop|rural|irrigation|farm",
    "Digital access and trust": r"digital divide|internet access|connectivity|cyber fraud|scam|privacy|data breach",
}

def find_repo_root(start: Path | None = None) -> Path:
    current = (start or Path.cwd()).resolve()
    for candidate in (current, *current.parents):
        if (candidate / "backend" / "system" / "SOP.md").is_file():
            return candidate
    raise FileNotFoundError("Could not locate repository root (backend/system/SOP.md).")

def classify_headline(headline: str) -> list[str]:
    value = headline.casefold()
    return [label for label, pattern in PROBLEM_TERMS.items() if re.search(pattern, value)]

def parse_rss(xml_text: str, limit: int = 10) -> list[dict[str, str]]:
    root = ET.fromstring(xml_text)
    found: list[dict[str, str]] = []
    for item in root.findall(".//item")[:limit]:
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        published = (item.findtext("pubDate") or "").strip()
        if title and link:
            found.append({"title": title, "url": link, "published": published})
    if not found:
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        for entry in root.findall(".//atom:entry", ns)[:limit]:
            title = (entry.findtext("atom:title", default="", namespaces=ns) or "").strip()
            link_el = entry.find("atom:link", ns)
            link = link_el.attrib.get("href", "") if link_el is not None else ""
            published = (entry.findtext("atom:updated", default="", namespaces=ns) or "").strip()
            if title and link:
                found.append({"title": title, "url": link, "published": published})
    return found

def _http_json(url: str, token: str | None = None) -> tuple[Any, int]:
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "SUPREMESETUHUB-Daily-Intelligence"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8")), response.status
    except urllib.error.HTTPError as exc:
        return {"error": str(exc)}, exc.code
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        return {"error": str(exc)}, 0

def github_snapshot(repo: str, token: str | None, branch: str = "main") -> dict[str, Any]:
    base = f"https://api.github.com/repos/{repo}"
    snapshot: dict[str, Any] = {"repository": repo, "branch": branch, "api_status": "BLOCKED"}
    if not token:
        snapshot["message"] = "GITHUB_TOKEN is not available; GitHub API checks were not run."
        return snapshot
    commit, status = _http_json(f"{base}/commits/{urllib.parse.quote(branch)}", token)
    if status == 200 and isinstance(commit, dict):
        snapshot.update({"main_sha": commit.get("sha", ""), "commit_url": commit.get("html_url", ""), "commit_date": commit.get("commit", {}).get("committer", {}).get("date", ""), "api_status": "PASS"})
    else:
        snapshot["message"] = f"Could not read branch commit (HTTP {status})."
    runs, runs_status = _http_json(f"{base}/actions/runs?branch={urllib.parse.quote(branch)}&per_page=30", token)
    if runs_status == 200 and isinstance(runs, dict):
        snapshot["workflow_runs"] = [
            {"name": item.get("name"), "status": item.get("status"), "conclusion": item.get("conclusion"), "created_at": item.get("created_at"), "url": item.get("html_url")}
            for item in runs.get("workflow_runs", [])[:15]
        ]
    else:
        snapshot["workflow_runs_status"] = f"UNAVAILABLE_HTTP_{runs_status}"
        snapshot["workflow_runs"] = []
    prs, prs_status = _http_json(f"{base}/pulls?state=open&per_page=100", token)
    if prs_status == 200 and isinstance(prs, list):
        snapshot["open_pr_count"] = len(prs)
        snapshot["open_prs"] = [{"number": p.get("number"), "title": p.get("title"), "url": p.get("html_url")} for p in prs[:15]]
    else:
        snapshot["open_pr_status"] = f"UNAVAILABLE_HTTP_{prs_status}"
    alerts, alerts_status = _http_json(f"{base}/code-scanning/alerts?state=open&per_page=100", token)
    if alerts_status == 200 and isinstance(alerts, list):
        snapshot["open_code_scanning_alerts"] = len(alerts)
        snapshot["security_alert_status"] = "PASS"
    elif alerts_status in (403, 404):
        snapshot["security_alert_status"] = "NOT_CONFIGURED_OR_NOT_AUTHORIZED"
    else:
        snapshot["security_alert_status"] = f"UNAVAILABLE_HTTP_{alerts_status}"
    return snapshot

def fetch_research() -> tuple[list[dict[str, str]], list[str]]:
    articles: list[dict[str, str]] = []
    errors: list[str] = []
    for label, query, region in RESEARCH_FEEDS:
        params = urllib.parse.urlencode({"q": query, "hl": "en-IN" if region == "IN" else "en-US", "gl": region, "ceid": f"{region}:en"})
        url = f"https://news.google.com/rss/search?{params}"
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 SUPREMESETUHUB-research/1.0"})
        try:
            with urllib.request.urlopen(request, timeout=15) as response:
                parsed = parse_rss(response.read().decode("utf-8", errors="replace"), limit=8)
            for item in parsed:
                item["feed"] = label
                item["region"] = "Bharat" if region == "IN" else "Global"
                articles.append(item)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ET.ParseError) as exc:
            errors.append(f"{label}: {exc}")
    unique: dict[str, dict[str, str]] = {}
    for article in articles:
        unique.setdefault(article["url"], article)
    return list(unique.values()), errors

def build_problem_signals(articles: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    grouped: dict[str, list[dict[str, str]]] = {}
    for article in articles:
        for category in classify_headline(article.get("title", "")):
            grouped.setdefault(category, []).append(article)
    return grouped

def _status(path: Path) -> str:
    return "PASS" if path.exists() else "NOT_CONFIGURED"

def build_report(root: Path, repo: str, branch: str, skip_research: bool = False) -> tuple[str, dict[str, Any]]:
    now = dt.datetime.now(dt.timezone.utc)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    gh = github_snapshot(repo, token, branch)
    technical: list[tuple[str, str, str]] = []
    for name, relative in LAYER_PATHS.items():
        technical.append((name, _status(root / relative), relative))
    for name, relative in PLATFORM_PATHS.items():
        technical.append((name, _status(root / relative), relative))
    for name, relative in [
        ("SOP", "backend/system/SOP.md"),
        ("MASTER_WORK_LIST", "backend/system/MASTER_WORK_LIST.md"),
        ("SYSTEM_WORK_CATALOG", "backend/system/SYSTEM_WORK_CATALOG.md"),
        ("ROOT_EXECUTABLE_WORKFLOW", ".github/workflows/system-intelligence-daily.yml"),
        ("BACKEND_WORKFLOW_MIRROR", "backend/.github/workflows/system-intelligence-daily.yml"),
    ]:
        technical.append((name, _status(root / relative), relative))
    if skip_research:
        articles, research_errors = [], ["Research skipped for pull-request validation."]
        research_status = "SKIPPED"
    else:
        articles, research_errors = fetch_research()
        research_status = "PASS" if articles else "WARNING"
    signals = build_problem_signals(articles)
    counts = {key: sum(1 for _, status, _ in technical if status == key) for key in ("PASS", "FAIL", "WARNING", "NOT_CONFIGURED")}
    lines = [
        "# SUPREMESETUHUB — Daily System Intelligence Report",
        "",
        f"- Generated (UTC): {now.isoformat(timespec='seconds')}",
        f"- Repository: {repo}",
        f"- Branch reviewed: {branch}",
        f"- Latest main SHA: {gh.get('main_sha', 'UNAVAILABLE')}",
        f"- GitHub API status: {gh.get('api_status', 'UNKNOWN')}",
        "",
        "## 1. Technical health",
        "",
        "| Component | Status | Evidence path |",
        "|---|---|---|",
    ]
    lines.extend(f"| {name} | {status} | `{path}` |" for name, status, path in technical)
    lines.extend(["", f"Counts: PASS {counts['PASS']} · NOT CONFIGURED {counts['NOT_CONFIGURED']}.", ""])
    lines.extend(["## 2. GitHub activity", ""])
    lines.append(f"- Open pull requests: {gh.get('open_pr_count', 'UNAVAILABLE')}")
    lines.append(f"- Open code-scanning alerts: {gh.get('open_code_scanning_alerts', gh.get('security_alert_status', 'UNAVAILABLE'))}")
    lines.append("")
    for run in gh.get("workflow_runs", []):
        lines.append(f"- [{run.get('name') or 'Workflow'}]({run.get('url')}) — {run.get('status')} / {run.get('conclusion') or 'in progress'} — {run.get('created_at')}")
    if not gh.get("workflow_runs"):
        lines.append("- Workflow run history unavailable.")
    lines.extend(["", "## 3. Bharat and Global public research signals", "", f"- Research status: **{research_status}**", f"- Headlines collected: {len(articles)}", "- These are news-discovery signals, not official statistics or proof of population-wide prevalence.", ""])
    for article in articles[:30]:
        lines.append(f"- **{article['region']} · {article['feed']}** — [{article['title']}]({article['url']}) ({article.get('published') or 'publication date unavailable'})")
    if not articles:
        lines.append("- No research headlines were retrieved in this run.")
    lines.extend(["", "## 4. Candidate people-problem signals", "", "The following categories are inferred only from headline keywords. They are leads for deeper source review and voluntary user research, not validated problem rankings.", ""])
    if signals:
        for category, items in sorted(signals.items(), key=lambda pair: len(pair[1]), reverse=True):
            lines.append(f"### {category} — {len(items)} headline signal(s)")
            for item in items[:5]:
                lines.append(f"- [{item['title']}]({item['url']})")
            lines.append("- **Confidence:** Low; validate with official statistics, high-quality studies and consent-based interviews.")
            lines.append("- **Next step:** Map current alternatives, verify the unmet need, then run a small user validation test.")
            lines.append("")
    else:
        lines.append("- No keyword-matched problem signals in retrieved headlines. This does not mean there are no people problems.")
    lines.extend([
        "",
        "## 5. Future watchlist (not a prediction)",
        "",
        "- Review repeated signals over multiple days before identifying a trend.",
        "- For each validated trend, assess 3-, 12- and 36-month scenarios, drivers, uncertainty and early-warning indicators.",
        "- Do not present a forecast or a solution idea as fact; require evidence and human review.",
        "",
        "## 6. Unique-solution opportunity process",
        "",
        "No idea is labelled unique by this automated report. Before recommending a build: identify the user segment and root problem; compare existing products/services; document the verified gap; estimate feasibility, cost, privacy/security/legal risk; and define a measurable prototype experiment.",
        "",
        "## 7. Access and research limitations",
        "",
        "- Repository checks inspect files and GitHub API metadata; they do not prove that a live server, VPS, hosting account, OS, cloud, WiFi, VPN, DNS, CDN, domain, website, web app or CMS is operational.",
        "- Platform folders marked NOT_CONFIGURED require architecture/path review before implementation.",
        "- Public headlines are secondary discovery evidence. They do not replace official datasets, market research or interviews.",
        "- Secrets, passwords, private keys and personal/private account data are never collected or printed.",
    ])
    if research_errors:
        lines.extend(["", "### Research source errors", ""])
        lines.extend(f"- {error}" for error in research_errors[:10])
    data = {"generated_at": now.isoformat(), "github": gh, "technical": [{"name": n, "status": s, "path": p} for n, s, p in technical], "research_status": research_status, "article_count": len(articles), "problem_signal_counts": {k: len(v) for k, v in signals.items()}, "research_errors": research_errors}
    return "\n".join(lines) + "\n", data

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "RAJESH-KHANDELWAL/SUPREMESETUHUB"))
    parser.add_argument("--branch", default="main")
    parser.add_argument("--output-dir", default="reports/daily-intelligence")
    parser.add_argument("--skip-research", action="store_true")
    args = parser.parse_args()
    root = find_repo_root()
    report, data = build_report(root, args.repo, args.branch, args.skip_research)
    date = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    output = (root / args.output_dir / f"{date}-daily-intelligence.md").resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(report, encoding="utf-8")
    (output.with_suffix(".json")).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as stream:
            stream.write(report)
    print(f"Report written: {output.relative_to(root)}")
    print(f"Main SHA: {data['github'].get('main_sha', 'UNAVAILABLE')}")
    print(f"Research: {data['research_status']} ({data['article_count']} headlines)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

"""Render the paper lists from papers.json. Run with --check to verify them."""

import argparse
import json
import re
import sys
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlencode, urlsplit, urlunsplit


ROOT = Path(__file__).resolve().parent
PHASES = ("Write", "Store", "Retrieve", "Execute", "Share & Propagate", "Forget & Rollback")
OBJECTIVES = ("Integrity", "Confidentiality", "Availability", "Governance")
OBJ_ABBR = {"Integrity": "I", "Confidentiality": "C", "Availability": "A", "Governance": "G"}
GOAL_LEGEND = " · ".join(f"**{short}** {name}" for name, short in OBJ_ABBR.items())
CATEGORIES = {
    "security": None,
    "adjacent": "Adjacent evidence",
    "survey": "Related surveys",
    "system": "Memory systems and capability benchmarks",
    "foundation": "Agent security and unlearning foundations",
}
REQUIRED = ("id", "name", "title", "year", "source", "pool", "category", "phases", "objectives", "survey", "locator", "evidence", "condition")
SURVEY = "https://arxiv.org/abs/2604.16548v6"
ID_PATTERNS = {
    "arxiv": r"arxiv:\d{4}\.\d{4,5}",
    "doi": r"doi:10\.\d{4,9}/\S+",
    "acl": r"acl:\d{4}\.[a-z0-9\-]+\.\d+",
    "bib": r"bib:[A-Za-z0-9\-_]+",
}


def anchor(text):
    """GitHub-style heading anchor."""
    text = re.sub(r"[^\w\- ]", "", text.lower())
    return text.replace(" ", "-")


def plausible_arxiv(identifier):
    """New-style arXiv IDs: YYMM.NNNN (2007-2014) or YYMM.NNNNN (2015 onward)."""
    m = re.fullmatch(r"(\d{2})(\d{2})\.(\d{4,5})", identifier)
    if not m:
        return False
    yy, mm, num = int(m.group(1)), int(m.group(2)), m.group(3)
    if not 1 <= mm <= 12 or (yy, mm) < (7, 4) or yy > date.today().year % 100:
        return False
    return len(num) == (5 if yy >= 15 else 4)


def arxiv_id(url):
    match = re.fullmatch(r"https://arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d{4,5})v[1-9]\d*(?:\.pdf)?", url)
    if not match or not plausible_arxiv(match[1]):
        raise ValueError(f"Expected a fixed arXiv version in {url}")
    return "arxiv:" + match[1]


def source_key(url):
    parts = urlsplit(url)
    host = parts.netloc.lower()
    if host in {"www.arxiv.org", "www.aclanthology.org"}:
        host = host.removeprefix("www.")
    # On these publication sites the URL path identifies the work. Other sites
    # may use ref or id to select a document, so preserve their query parameters.
    referral_hosts = {"arxiv.org", "aclanthology.org", "doi.org", "dx.doi.org", "www.doi.org",
                      "proceedings.neurips.cc", "proceedings.iclr.cc", "proceedings.mlr.press",
                      "www.usenix.org", "www.ndss-symposium.org", "conf.researchr.org"}
    params = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
              if not k.lower().startswith("utm_") and k.lower() not in {"utm", "gclid", "fbclid"}
              and not (k.lower() == "ref" and host in referral_hosts)]
    return urlunsplit((parts.scheme, host, parts.path.rstrip("/"),
                       urlencode(params), ""))


def paper_identifiers(paper):
    key = paper["id"]
    source = urlsplit(source_key(paper["source"]))
    identifiers = {key, *paper.get("aliases", [])}
    if paper.get("bibkey"):
        identifiers.add("bib:" + paper["bibkey"])
    arxiv = None
    if source.hostname == "arxiv.org":
        arxiv = arxiv_id(source.geturl())
        if paper.get("arxiv_url"):
            raise ValueError(f"{key}: use source alone for a primary arXiv link")
    elif paper.get("arxiv_url"):
        arxiv = arxiv_id(source_key(paper["arxiv_url"]))
    if arxiv:
        identifiers.add(arxiv)
    if key.startswith("arxiv:") and key != arxiv:
        raise ValueError(f"{key}: provide a matching, versioned arXiv link")
    source_id = None
    if source.hostname in {"doi.org", "dx.doi.org", "www.doi.org"}:
        source_id = "doi:" + unquote(source.path.lstrip("/")).lower()
    if source.hostname == "aclanthology.org":
        source_id = "acl:" + source.path.strip("/").removesuffix(".pdf")
    if source_id:
        if key.partition(":")[0] == source_id.partition(":")[0] and key.casefold() != source_id.casefold():
            raise ValueError(f"{key}: identifier disagrees with {paper['source']}")
        identifiers.add(source_id)
    for item in identifiers:
        pattern = ID_PATTERNS.get(item.partition(":")[0])
        if not pattern or not re.fullmatch(pattern, item):
            raise ValueError(f"{key}: invalid identifier {item}")
        if item.startswith("arxiv:") and item != arxiv:
            raise ValueError(f"{key}: arXiv alias needs a matching fixed version")
    # Comparison keys only. Keep the publisher's DOI verbatim in the catalogue.
    normalized = {item.casefold() for item in identifiers}
    for item in identifiers:
        value = item.casefold()
        if value.startswith("doi:10.48550/arxiv."):
            number = value.removeprefix("doi:10.48550/arxiv.")
            if plausible_arxiv(number):
                if arxiv and arxiv != "arxiv:" + number:
                    raise ValueError(f"{key}: arXiv DOI disagrees with the fixed preprint")
                normalized.add("arxiv:" + number)
        acl = re.fullmatch(r"doi:10\.18653/(?:v1/)?(\d{4}\.[a-z0-9-]+\.\d+)", value)
        if acl:
            acl_key = "acl:" + acl[1]
            if source_id and source_id.startswith("acl:") and source_id != acl_key:
                raise ValueError(f"{key}: DOI disagrees with the Anthology record")
            normalized.add(acl_key)
    return normalized


def validate(papers):
    seen_ids, seen_names, seen_titles, seen_sources = set(), set(), set(), set()
    for paper in papers:
        key = paper.get("id", "<missing id>")
        missing = [f for f in REQUIRED if f not in paper]
        if missing:
            raise ValueError(f"{key}: missing fields {', '.join(missing)}")
        identifiers = paper_identifiers(paper)
        overlap = seen_ids & identifiers
        if overlap:
            raise ValueError(f"{key}: duplicate paper identifier {sorted(overlap)}")
        seen_ids.update(identifiers)
        title = re.sub(r"[\W_]+", "", paper["title"].casefold())
        source = source_key(paper["source"])
        if not title or title in seen_titles or source in seen_sources:
            raise ValueError(f"{key}: empty title, duplicate title or duplicate source")
        seen_titles.add(title)
        seen_sources.add(source)
        if anchor(paper["name"]) in seen_names:
            raise ValueError(f"Duplicate display name: {paper['name']}")
        seen_names.add(anchor(paper["name"]))
        if paper["pool"] not in {"frontier", "curated"}:
            raise ValueError(f"{key}: unknown pool {paper['pool']}")
        if paper["category"] not in CATEGORIES:
            raise ValueError(f"{key}: unknown category {paper['category']}")
        for field, vocabulary in (("phases", PHASES), ("objectives", OBJECTIVES)):
            tags = paper[field]
            if not set(tags).issubset(vocabulary):
                raise ValueError(f"{key}: unknown {field} {sorted(set(tags) - set(vocabulary))}")
            if paper["category"] == "security" and not tags:
                raise ValueError(f"{key}: security papers need {field}")
        source = paper["source"]
        if not source.startswith("https://"):
            raise ValueError(f"{key}: source must be an https URL")
        if paper["evidence"] and not (paper["locator"] and paper["condition"]):
            raise ValueError(f"{key}: an evidence note needs a source location and a condition")
        if paper["pool"] == "curated" and not (paper["survey"] or paper["evidence"]):
            raise ValueError(f"{key}: curated papers need a survey location or an evidence note")
        if paper["pool"] == "frontier" and not paper.get("added"):
            raise ValueError(f"{key}: frontier papers need an added date")


def publication_line(p):
    line = " · ".join(part for part in (p.get("authors"), f"{p['venue']} {p['year']}") if part)
    if p.get("arxiv_url"):
        label = "earlier title on arXiv" if p.get("preprint_title") else "arXiv"
        tooltip = f' "{p["preprint_title"]}"' if p.get("preprint_title") else ""
        line += f" ([{label}]({p['arxiv_url']}{tooltip}))"
    return line


def openreview_matches(papers):
    """Flag similar titles for human review when a frontier entry uses OpenReview."""
    for i, candidate in enumerate(papers):
        if candidate["pool"] != "frontier" or urlsplit(candidate["source"]).hostname != "openreview.net":
            continue
        title = " ".join(re.findall(r"\w+", candidate["title"].casefold()))
        for j, other in enumerate(papers):
            if i == j or (j < i and other["pool"] == "frontier" and
                          urlsplit(other["source"]).hostname == "openreview.net"):
                continue
            known = " ".join(re.findall(r"\w+", other["title"].casefold()))
            if SequenceMatcher(None, title, known, autojunk=False).ratio() >= 0.90:
                yield candidate["id"], other["id"]


def paper_cell(p):
    return f"[{p['name']}]({p['source']} \"{p['title'].replace(chr(34), '')}\") · {publication_line(p)}"


def sort_key(p):
    return (-int(p["year"] or 0), p["name"].lower())


def phase_table(papers):
    rows = ["| Study | Goals | In v6 |", "| --- | --- | --- |"]
    for p in sorted(papers, key=sort_key):
        objs = " ".join(OBJ_ABBR[o] for o in OBJECTIVES if o in p["objectives"]) or "—"
        study = paper_cell(p)
        reference = ", ".join(p["survey"])
        if p["evidence"]:
            reference += f" · [Evidence](#{anchor(p['name'])})"
        rows.append(f"| {study} | {objs} | {reference} |")
    return rows


def plain_table(papers):
    rows = ["| Study | In v6 |", "| --- | --- |"]
    for p in sorted(papers, key=sort_key):
        ref = ", ".join(p["survey"])
        if p.get("context"):
            ref += ". " + p["context"]
        if p["evidence"]:
            ref += f" · [Evidence](#{anchor(p['name'])})"
        rows.append(f"| {paper_cell(p)} | {ref} |")
    return rows


def evidence_block(p, heading="###"):
    lines = [f"{heading} {p['name']}", "", f"[{p['title']}]({p['source']})", "",
             " · ".join(p["phases"]) + " | " + " · ".join(p["objectives"]), "",
             f"**Observed.** {p['evidence']}", "",
             f"**Condition.** {p['condition']}", "",
             f"Source location: {p['locator']}.", ""]
    if p["survey"]:
        locations = ["[Table 4](https://arxiv.org/html/2604.16548v6#A7)" if item == "Table 4" else item for item in p["survey"]]
        lines += [f"Survey: [v6]({SURVEY}), {', '.join(locations)}.", ""]
    return lines


def render_curated(papers):
    security = [p for p in papers if p["category"] == "security"]
    placed = [p for p in papers if p["phases"]]
    n_notes = sum(1 for p in papers if p["evidence"])
    cited = sum(bool(p["survey"]) for p in papers)
    later = len(papers) - cited
    added = f" Additional papers reviewed since v6: {later}." if later else ""
    lines = [
        "# Curated papers", "",
        f"[Survey v6]({SURVEY}) · [Evidence notes](#evidence-notes) · [Frontier papers](FRONTIER.md)", "",
        f"This index covers {cited} of the 140 references in v6.{added} "
        "Seven cognitive-science references cited in Appendix B are outside the scope of this paper list. "
        f"Open an evidence note to inspect the observation, comparison and source location for any of the {n_notes} annotated studies.", "",
        "## Coverage", "",
        "Choose a phase to browse. Each cell counts security papers carrying both tags. "
        "A paper can contribute to several cells, including pairs without a separate experiment.", "",
        "The phase lists also include systems and foundations placed in Figure 1. These carry a dash in the Goals column and are excluded from the matrix.", "",
        GOAL_LEGEND, "",
        "| Phase | I | C | A | G | Papers |",
        "| --- | " + " | ".join("---" for _ in OBJECTIVES) + " | --- |",
    ]
    for ph in PHASES:
        in_phase = [p for p in security if ph in p["phases"]]
        counts = [str(sum(1 for p in in_phase if o in p["objectives"])) for o in OBJECTIVES]
        lines.append(f"| [{ph}](#{anchor(ph)}) | " + " | ".join(counts) + f" | {len(in_phase)} |")
    others = [f"[{title}](#{anchor(title)}) ({sum(1 for p in papers if p['category'] == cat)})"
              for cat, title in CATEGORIES.items() if title]
    lines += ["", "Also listed: " + " · ".join(others) + f" · [Evidence notes](#evidence-notes) ({n_notes}).", ""]
    for ph in PHASES:
        lines += [f"## {ph}", "", GOAL_LEGEND, ""] + phase_table([p for p in placed if ph in p["phases"]]) + [""]
    for cat, title in CATEGORIES.items():
        if title:
            lines += [f"## {title}", ""] + plain_table([p for p in papers if p["category"] == cat]) + [""]
    lines += ["## Evidence notes", ""]
    for p in sorted([p for p in papers if p["evidence"]], key=lambda p: p["name"].lower()):
        lines += evidence_block(p)
    return "\n".join(lines).rstrip() + "\n"


def render_frontier(papers):
    lines = [
        "# Frontier papers", "",
        "Candidate papers with provisional tags. Maintainers review the primary source before promotion.", "",
        "[About this list](README.md)", "",
    ]
    if not papers:
        return "\n".join(lines + ["No open candidates.", ""])
    if len(papers) > 1:
        lines += [f"- [{p['name']}](#{anchor(p['name'])}) · {p['added']}"
                  for p in sorted(papers, key=lambda p: p["added"], reverse=True)] + [""]
    for p in sorted(papers, key=lambda p: p["added"], reverse=True):
        lines += [f"## {p['name']}", "", f"[{p['title']}]({p['source']})", "",
                  f"{publication_line(p)} · Added {p['added']}", "",
                  "Provisional tags: " + " · ".join(p["phases"]) + " | " + " · ".join(p["objectives"]) + ".", ""]
        if p.get("note"):
            lines += [f"**Why track it?** {p['note']}", ""]
        if p["evidence"]:
            lines += [f"**Observed.** {p['evidence']}", ""]
        if p["condition"]:
            lines += [f"**Condition.** {p['condition']}", ""]
        if p["locator"]:
            lines += [f"Source location: {p['locator']}.", ""]
    return "\n".join(lines).rstrip() + "\n"


def check_readme_links(curated_text):
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    anchors = {anchor(m) for m in re.findall(r"^#+ (.+)$", curated_text, re.M)}
    broken = [a for a in re.findall(r"CURATED\.md#([\w\-]+)", readme) if a not in anchors]
    if broken:
        raise SystemExit("README links to missing anchors in CURATED.md: " + ", ".join(broken))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify that the rendered lists are current")
    args = parser.parse_args()
    papers = json.loads((ROOT / "papers.json").read_text(encoding="utf-8"))
    validate(papers)
    for candidate, related in openreview_matches(papers):
        print(f"Review similar titles before merging: {candidate} and {related}", file=sys.stderr)
    outputs = {
        "CURATED.md": render_curated([p for p in papers if p["pool"] == "curated"]),
        "FRONTIER.md": render_frontier([p for p in papers if p["pool"] == "frontier"]),
    }
    check_readme_links(outputs["CURATED.md"])
    stale = []
    for name, content in outputs.items():
        target = ROOT / name
        if not args.check:
            target.write_text(content, encoding="utf-8")
        elif not target.exists() or target.read_text(encoding="utf-8") != content:
            stale.append(name)
    if stale:
        raise SystemExit("Run python3 render.py to update " + ", ".join(stale))
    if not args.check:
        print(f"Rendered {len(papers)} papers.")


if __name__ == "__main__":
    main()

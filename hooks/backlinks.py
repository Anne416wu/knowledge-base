"""Inject a "反向链接" section into every MkDocs page.

Builds a reverse index from Markdown links (not wikilinks), so the Obsidian
vault can keep using normal Markdown links and still get backlinks on the
published site.
"""

from __future__ import annotations

import posixpath
import re
from urllib.parse import unquote

_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
_H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
_FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)

_backlinks: dict[str, set[str]] = {}
_titles: dict[str, str] = {}


def _title(text: str) -> str | None:
    fm = _FM_RE.match(text)
    if fm:
        for line in fm.group(1).splitlines():
            if line.startswith("title:"):
                return line.split(":", 1)[1].strip().strip("\"'")
    h1 = _H1_RE.search(text)
    return h1.group(1) if h1 else None


def on_files(files, config):
    global _backlinks, _titles

    pages: dict[str, tuple[str, str]] = {}
    for file in files.documentation_pages():
        if not file.abs_src_path:
            continue
        try:
            text = open(file.abs_src_path, encoding="utf-8").read()
        except OSError:
            continue
        pages[file.src_uri] = (text, _title(text) or file.src_uri)

    backlinks: dict[str, set[str]] = {}
    for src, (text, _) in pages.items():
        for match in _LINK_RE.finditer(text):
            target = match.group(1).strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            target = target.split(' "', 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:", "#", "/")):
                continue
            target = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not target.endswith(".md"):
                continue
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(src), target))
            if resolved in pages:
                backlinks.setdefault(resolved, set()).add(src)

    _backlinks = backlinks
    _titles = {uri: title for uri, (_, title) in pages.items()}


def on_page_markdown(markdown, page, config, files):
    src = page.file.src_uri
    refs = _backlinks.get(src, set()) - {src}
    if not refs or not page.file.url:
        return markdown

    lines = ["", "---", "", "## 反向链接", ""]
    for ref in sorted(refs, key=lambda uri: _titles.get(uri, uri)):
        rel = posixpath.relpath(ref, posixpath.dirname(src))
        lines.append(f"- [{_titles.get(ref, ref)}]({rel})")

    if len(lines) == 5:
        return markdown
    return markdown.rstrip() + "\n" + "\n".join(lines) + "\n"

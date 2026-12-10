"""Generate the "最新更新" page from Git history at build time.

The page ``latest.md`` contains a ``<!-- LATEST_UPDATES -->`` placeholder. This
hook replaces it with a table of the 30 content pages with the newest creation
time, ordered by the first commit that added each page.

Anchors are resolved through ``os.path.realpath`` because ``docs/`` contains
symlinks to the vault root; Git only knows the real repository paths.
"""

from __future__ import annotations

import os
import re
import subprocess
from datetime import datetime, timedelta, timezone
from urllib.parse import urljoin

PLACEHOLDER = "<!-- LATEST_UPDATES -->"
TARGET_SRC_URI = "latest.md"
MAX_ROWS = 30

_FRONTMATTER_RE = re.compile(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", re.DOTALL)
_H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)

_SKIP_SRC_URIS = {"index.md", "tags.md", "latest.md", "skills-annewqx/skills-annewqx-index.md"}
_SKIP_SRC_PREFIXES = ("99_Templates/", "docs/")
_MIGRATION_MARKERS = (
    "restructured mkdocs",
    "restructure knowledge base",
    "flatten single-file",
)


def _page_title(text: str, src_uri: str) -> str:
    match = _FRONTMATTER_RE.match(text)
    if match:
        for line in match.group(1).splitlines():
            if line.startswith("title:"):
                title = line.split(":", 1)[1].strip().strip("\"'")
                if title:
                    return title
    h1 = _H1_RE.search(text)
    if h1:
        return h1.group(1).strip()
    return os.path.splitext(os.path.basename(src_uri))[0]


def _git_root(start: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=start,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if result.returncode != 0:
        return None
    root = result.stdout.strip()
    return os.path.realpath(root) if root else None


def _commit_index(root: str) -> dict[str, tuple[int, str, str]]:
    """Map repository-relative path -> earliest (timestamp, short sha, subject)."""
    command = [
        "git",
        "-c",
        "core.quotepath=false",
        "log",
        "--no-merges",
        "--pretty=format:%x1e%at%x09%h%x09%s",
        "--name-only",
        "-z",
    ]
    result = subprocess.run(
        command,
        cwd=root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "git log failed")

    index: dict[str, tuple[int, str, str]] = {}
    for block in result.stdout.split("\x1e"):
        block = block.strip("\n")
        if not block:
            continue
        header, _, paths = block.partition("\n")
        fields = header.split("\t")
        if len(fields) < 3:
            continue
        try:
            timestamp = int(fields[0])
        except ValueError:
            continue
        sha, subject = fields[1], fields[2]
        for chunk in paths.split("\0"):
            for raw_path in chunk.splitlines():
                path = raw_path.strip()
                if not path:
                    continue
                # git log is newest-first: overwriting leaves the first commit
                # that touched the path, i.e. its creation time.
                index[path] = (timestamp, sha, subject)
    return index


def _frontmatter_created(text: str) -> int | None:
    """Read an optional explicit creation time from frontmatter."""
    match = _FRONTMATTER_RE.match(text)
    if not match:
        return None
    for line in match.group(1).splitlines():
        if not line.startswith(("created:", "createTime:")):
            continue
        value = line.split(":", 1)[1].strip().strip("\"'")
        if not value:
            return None
        try:
            moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
        if moment.tzinfo is None:
            moment = moment.replace(tzinfo=timezone(timedelta(hours=8)))
        return int(moment.timestamp())
    return None


def _china_time(timestamp: int) -> str:
    try:
        from zoneinfo import ZoneInfo

        moment = datetime.fromtimestamp(timestamp, ZoneInfo("Asia/Shanghai"))
    except Exception:
        moment = datetime.fromtimestamp(
            timestamp, timezone(timedelta(hours=8))
        )
    return moment.strftime("%Y-%m-%d")


def _escape_cell(value: str) -> str:
    return value.replace("\r", " ").replace("\n", " ").replace("|", "\\|").strip()


def _build_table(page, config, files) -> str:
    config_dir = os.path.dirname(os.path.abspath(config.config_file_path))
    root = _git_root(config_dir)
    if not root:
        return "> 当前构建环境无法获取 Git 历史，暂时无法生成更新列表。"

    try:
        commits = _commit_index(root)
    except (OSError, subprocess.SubprocessError, RuntimeError):
        return "> 读取 Git 历史失败，暂时无法生成更新列表。"

    rows: list[tuple[int, str, str, str]] = []
    for file in files.documentation_pages():
        src_uri = file.src_uri
        if src_uri in _SKIP_SRC_URIS or src_uri.startswith(_SKIP_SRC_PREFIXES):
            continue
        if not file.abs_src_path or not file.url:
            continue

        try:
            real_path = os.path.realpath(file.abs_src_path)
            rel_path = os.path.relpath(real_path, root).replace(os.sep, "/")
        except (OSError, ValueError):
            continue
        if rel_path.startswith("../"):
            continue

        record = commits.get(rel_path)
        if not record:
            continue

        try:
            with open(file.abs_src_path, encoding="utf-8", errors="replace") as handle:
                text = handle.read()
            title = _page_title(text, src_uri)
            created = _frontmatter_created(text)
        except OSError:
            title = os.path.splitext(os.path.basename(src_uri))[0]
            created = None

        subject = record[2]
        if created is None and any(
            marker in subject.lower() for marker in _MIGRATION_MARKERS
        ):
            continue

        url = urljoin(config.site_url or "", file.url)
        rows.append((created or record[0], title, url, subject))

    if not rows:
        return "> 暂无可用的页面更新记录。"

    rows.sort(key=lambda row: row[0], reverse=True)

    lines = [
        "| 创建日期 | 页面 | 首次提交 |",
        "| --- | --- | --- |",
    ]
    for timestamp, title, url, subject in rows[:MAX_ROWS]:
        lines.append(
            f"| {_china_time(timestamp)} "
            f"| [{_escape_cell(title)}]({url}) "
            f"| {_escape_cell(subject)} |"
        )
    return "\n".join(lines)


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri != TARGET_SRC_URI:
        return markdown
    if PLACEHOLDER not in markdown:
        return markdown

    try:
        table = _build_table(page, config, files)
    except Exception:
        table = "> 生成更新列表时出现异常，请稍后重试。"

    return markdown.replace(PLACEHOLDER, table)

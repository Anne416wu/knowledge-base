"""Rewrite documentation page URLs using a frontmatter ``slug``.

The source files keep their Chinese names (the Obsidian vault and all internal
Markdown links depend on them). Only the generated site path changes: a page
with ``slug: l1/cli-tui/pi`` is written to ``site/l1/cli-tui/pi/index.html``
instead of a percent-encoded Chinese path.

For every old destination a tiny meta-refresh page is written in
``on_post_build`` so existing bookmarks and external links keep working.
"""

from __future__ import annotations

import html
import os
import posixpath
import re

from mkdocs.exceptions import PluginError

_FRONTMATTER_RE = re.compile(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", re.DOTALL)
_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9/_-]*$")

_redirects: dict[str, str] = {}
_page_destinations: set[str] = set()

# Pages removed when their content moved into the Matt Pocock guide.
_LEGACY_REDIRECTS = {
    "skills/pocock-skills/index.html": "l2/matt-pocock-skills/",
    "skills/writing-issues/index.html": "l2/matt-pocock-skills/",
}


def _frontmatter_slug(path: str) -> str | None:
    with open(path, encoding="utf-8-sig") as handle:
        text = handle.read()
    match = _FRONTMATTER_RE.match(text)
    if not match:
        return None
    for line in match.group(1).splitlines():
        if line.startswith("slug:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    return None


def _validate_slug(slug: str, src_uri: str) -> None:
    if (
        not slug
        or slug.startswith("/")
        or slug.endswith("/")
        or "//" in slug
        or not _SLUG_RE.fullmatch(slug)
    ):
        raise PluginError(
            f"Invalid slug {slug!r} for {src_uri!r}: slugs must be lowercase, "
            "match ^[a-z0-9][a-z0-9/_-]*$, and have no leading, trailing, or "
            "doubled slashes."
        )


def on_files(files, config):
    global _page_destinations, _redirects

    if not config.use_directory_urls:
        raise PluginError(
            "hooks/url_slugs.py requires use_directory_urls: true in mkdocs.yml."
        )

    redirects: dict[str, str] = {}
    slugs: dict[str, str] = {}
    destinations: dict[str, str] = {}

    for file in files.documentation_pages():
        if file.src_uri == "index.md":
            continue

        slug = _frontmatter_slug(file.abs_src_path)
        if slug is None:
            raise PluginError(
                f"Missing 'slug' in frontmatter for {file.src_uri!r}. "
                "Every page except the root index.md needs one."
            )
        _validate_slug(slug, file.src_uri)

        if slug in slugs:
            raise PluginError(
                f"Duplicate slug {slug!r}: used by both {slugs[slug]!r} and "
                f"{file.src_uri!r}."
            )
        slugs[slug] = file.src_uri

        new_dest = f"{slug}/index.html"
        if new_dest in destinations:
            raise PluginError(
                f"Duplicate destination {new_dest!r}: used by both "
                f"{destinations[new_dest]!r} and {file.src_uri!r}."
            )
        destinations[new_dest] = file.src_uri

        old_dest = file.dest_uri
        if old_dest != new_dest:
            redirects[old_dest] = slug + "/"

        file.url = slug + "/"
        file.dest_uri = new_dest
        file.abs_dest_path = os.path.normpath(os.path.join(file.dest_dir, new_dest))

    _redirects = redirects
    _redirects.update(_LEGACY_REDIRECTS)
    _page_destinations = set(destinations)


def _redirect_html(target: str) -> str:
    escaped = html.escape(target, quote=True)
    return (
        "<!doctype html>\n"
        '<html lang="zh">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        '  <meta name="robots" content="noindex">\n'
        f'  <meta http-equiv="refresh" content="0; url={escaped}">\n'
        f'  <link rel="canonical" href="{escaped}">\n'
        "  <title>Redirecting…</title>\n"
        "</head>\n"
        "<body>\n"
        f'  <p>This page has moved to <a href="{escaped}">{escaped}</a>.</p>\n'
        "</body>\n"
        "</html>\n"
    )


def on_post_build(config):
    for old_dest, new_url in _redirects.items():
        if old_dest in _page_destinations:
            continue

        target = posixpath.relpath(new_url.rstrip("/"), posixpath.dirname(old_dest))
        if target == ".":
            target = "./"
        elif not target.startswith((".", "/")):
            target = "./" + target
        target = target.rstrip("/") + "/"

        output_path = os.path.join(config.site_dir, old_dest)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(_redirect_html(target))

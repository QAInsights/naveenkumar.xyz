#!/usr/bin/env python3
"""Render the YAML/JSON content into index.html for agents that do not run JavaScript."""

import html
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
INDENT = "&nbsp;&nbsp;"
BREAK = "<br/>"


def escape(value):
    return html.escape(str(value), quote=True)


def js_json(value):
    return escape(json.dumps(value, ensure_ascii=False, separators=(",", ":")))


def load_yaml(name):
    return yaml.safe_load((ROOT / "data" / name).read_text(encoding="utf-8"))


def load_json(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def render_header(data):
    rows = "".join(
        f'<div><span class="string">{escape(key)}:</span> <span class="header-name">{escape(value)}</span></div>'
        for key, value in data.items()
    )
    return f'<div style="flex: 1; text-align: center;">{rows}</div>'


def render_about(value):
    return (
        '<span class="key">about:</span>'
        f'<span class="string" style="padding-left: 50px;">{INDENT}{js_json(value)}{BREAK}{BREAK}</span>'
    )


def render_stack(stack):
    entries = [
        ("languages", stack.get("languages", [])),
        ("frameworks", stack.get("frameworks", [])),
        ("testing", stack.get("testing", [])),
        ("frontend", stack.get("frontend", [])),
        ("tools_os", stack.get("tools_os", [])),
    ]
    rows = "".join(
        '<div>'
        f'<span class="stack-key">{escape(key)}:</span>'
        f'<span class="stack-value">{js_json(value)}</span>'
        '</div>'
        for key, value in entries
    )
    return f'<span class="key">stack:</span>{BREAK}<div class="stack-container">{rows}<br/></div>'


def render_entries(key, items, fields):
    rendered = [f'<span class="key">{escape(key)}:</span>{BREAK}']
    for item in items:
        rows = []
        for index, field in enumerate(fields):
            prefix = "- " if index == 0 else "   "
            rows.append(
                '<div>'
                f'<span class="entry-key">{escape(prefix + field + ":")}</span>'
                f'<span class="entry-value">{escape(item[field])}</span>'
                '</div>'
            )
        rendered.append(f'<div class="entry-container">{"".join(rows)}</div>')
    rendered.append("<br/>")
    return "".join(rendered)


def render_certifications(items):
    rendered = [f'<span class="key">certifications:</span>{BREAK}']
    for item in items:
        rendered.append(
            f'<span class="string" style="margin-left: 25px;">-{INDENT}{escape(item)}{BREAK}</span>'
        )
    return "".join(rendered)


def render_content(me):
    return "".join(
        [
            render_about(me["about"]),
            render_stack(me["stack"]),
            render_entries("experience", me["experience"], ["company", "position", "year"]),
            render_entries("education", me["education"], ["degree", "university", "year"]),
            render_certifications(me["certifications"]),
        ]
    )


def render_link_list(key, items, string_class=False, trailing_break=False):
    rendered = [f'<span class="key">{escape(key)}:</span>{BREAK}']
    for item in items:
        classes = ' class="string"' if string_class else ""
        if item.get("url"):
            label = f'<a href="{escape(item["url"])}" target="_blank">{escape(item["name"])}</a>'
        else:
            label = escape(item["name"])
        rendered.append(
            f'<span{classes} style="margin-left: 25px;">-{INDENT}{label}{BREAK}</span>'
        )
    if trailing_break:
        rendered.append("<br/>")
    return "".join(rendered)


def render_sidebar(connect, projects, aistack):
    return "".join(
        [
            render_link_list("connect", connect, trailing_break=True),
            render_link_list("projects", projects, string_class=True),
            "<br/>",
            render_link_list("ai stack", aistack, string_class=True),
        ]
    )


def replace_between(document, start, end, content):
    pattern = re.escape(start) + r".*?" + re.escape(end)
    replacement = start + content + end
    updated, count = re.subn(pattern, lambda _: replacement, document, count=1, flags=re.DOTALL)
    if count != 1:
        raise RuntimeError(f"Could not replace static content marker {start}")
    return updated


def main():
    me = load_yaml("me.yaml")
    connect = load_yaml("connect.yaml")["connect"]
    projects = load_yaml("projects.yaml")["projects"]
    aistack = load_json("aistack.json")["aistack"]
    header = load_json("head.json")

    document = INDEX.read_text(encoding="utf-8")
    document = replace_between(document, "<!-- STATIC_HEADER_START -->", "<!-- STATIC_HEADER_END -->", render_header(header))
    document = replace_between(document, "<!-- STATIC_CONTENT_START -->", "<!-- STATIC_CONTENT_END -->", render_content(me))
    document = replace_between(document, "<!-- STATIC_SIDEBAR_START -->", "<!-- STATIC_SIDEBAR_END -->", render_sidebar(connect, projects, aistack))
    INDEX.write_text(document, encoding="utf-8")
    print("Rendered static content into index.html")


if __name__ == "__main__":
    main()

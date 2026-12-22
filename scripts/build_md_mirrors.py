#!/usr/bin/env python3
"""Zero-cloaking SSOT HTML -> Markdown mirror compiler for lapisa.io.

Compiles the 11 canonical public HTML pages into semantically identical static
`.md` mirrors in the repository root using Python 3 stdlib only.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass, field
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

ORIGIN = "https://lapisa.io"
CONTENT_SIGNAL = "ai-train=yes, search=yes, ai-input=yes"

PAGES: list[tuple[str, str, str]] = [
    ("index.html", "index.md", f"{ORIGIN}/"),
    ("review.html", "review.md", f"{ORIGIN}/review"),
    ("platform.html", "platform.md", f"{ORIGIN}/platform"),
    ("pricing.html", "pricing.md", f"{ORIGIN}/pricing"),
    ("compare.html", "compare.md", f"{ORIGIN}/compare"),
    ("benchmark.html", "benchmark.md", f"{ORIGIN}/benchmark"),
    ("onboarding.html", "onboarding.md", f"{ORIGIN}/onboarding"),
    ("docs.html", "docs.md", f"{ORIGIN}/docs"),
    ("security.html", "security.md", f"{ORIGIN}/security"),
    ("privacy.html", "privacy.md", f"{ORIGIN}/privacy"),
    ("terms.html", "terms.md", f"{ORIGIN}/terms"),
]

VOID_TAGS = frozenset(
    {
        "area",
        "base",
        "br",
        "col",
        "embed",
        "hr",
        "img",
        "input",
        "link",
        "meta",
        "param",
        "source",
        "track",
        "wbr",
        "path",
        "circle",
        "rect",
        "line",
        "polyline",
        "polygon",
        "ellipse",
    }
)

SKIP_TAGS = frozenset({"svg", "script", "style", "footer"})


@dataclass
class Node:
    tag: str  # "#text" for text nodes
    attrs: dict[str, str] = field(default_factory=dict)
    text: str = ""
    children: list[Node] = field(default_factory=list)

    def classes(self) -> set[str]:
        raw = self.attrs.get("class", "")
        return set(raw.split()) if raw else set()

    def has_class(self, name: str) -> bool:
        return name in self.classes()


class DOMBuilder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Node(tag="#root")
        self.stack: list[Node] = [self.root]

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_l = tag.lower()
        attr_map = {k.lower(): ("" if v is None else v) for k, v in attrs}
        node = Node(tag=tag_l, attrs=attr_map)
        self.stack[-1].children.append(node)
        if tag_l not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        tag_l = tag.lower()
        attr_map = {k.lower(): ("" if v is None else v) for k, v in attrs}
        node = Node(tag=tag_l, attrs=attr_map)
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()
        for idx in range(len(self.stack) - 1, 0, -1):
            if self.stack[idx].tag == tag_l:
                del self.stack[idx:]
                break

    def handle_data(self, data: str) -> None:
        if data:
            self.stack[-1].children.append(Node(tag="#text", text=data))


def parse_html(source: str) -> Node:
    parser = DOMBuilder()
    parser.feed(source)
    parser.close()
    return parser.root


def find_first(node: Node, tag: str) -> Node | None:
    if node.tag == tag:
        return node
    for child in node.children:
        found = find_first(child, tag)
        if found is not None:
            return found
    return None


def find_all(node: Node, tag: str) -> list[Node]:
    results: list[Node] = []
    if node.tag == tag:
        results.append(node)
    for child in node.children:
        results.extend(find_all(child, tag))
    return results


def is_skipped(node: Node) -> bool:
    if node.tag in SKIP_TAGS:
        return True
    if node.attrs.get("aria-hidden", "").lower() == "true":
        return True
    return False


def normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def raw_text(node: Node) -> str:
    if node.tag == "#text":
        return node.text
    if is_skipped(node):
        return ""
    return "".join(raw_text(c) for c in node.children)


def format_inline_code(text: str) -> str:
    cleaned = text.strip()
    if "`" in cleaned:
        return f"`` {cleaned} ``"
    return f"`{cleaned}`"


def resolve_href(href: str, canonical: str) -> str:
    href = href.strip()
    if href.startswith("/"):
        return f"{ORIGIN}{href}"
    if href.startswith("#"):
        return f"{canonical}{href}"
    return href


def render_inline(node: Node, canonical: str) -> str:
    if node.tag == "#text":
        return re.sub(r"\s+", " ", node.text)
    if is_skipped(node):
        return ""

    tag = node.tag
    if tag == "br":
        return "  \n"
    if tag == "code":
        content = raw_text(node).strip()
        return format_inline_code(content) if content else ""
    if tag in ("strong", "b"):
        inner = normalize_ws("".join(render_inline(c, canonical) for c in node.children))
        return f"**{inner}**" if inner else ""
    if tag in ("em", "i"):
        inner = normalize_ws("".join(render_inline(c, canonical) for c in node.children))
        return f"*{inner}*" if inner else ""
    if tag == "a":
        inner = normalize_ws("".join(render_inline(c, canonical) for c in node.children))
        href = node.attrs.get("href", "").strip()
        if not inner:
            return ""
        if not href:
            return inner
        resolved = resolve_href(href, canonical)
        return f"[{inner}]({resolved})"

    parts = [render_inline(c, canonical) for c in node.children]
    return "".join(parts)


def render_inline_clean(node: Node, canonical: str) -> str:
    text = render_inline(node, canonical)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" ([.,;:!?])(?=\s|$|[)\]])", r"\1", text)
    return text.strip()


def render_children_inline(node: Node, canonical: str) -> str:
    text = "".join(render_inline(c, canonical) for c in node.children)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" ([.,;:!?])(?=\s|$|[)\]])", r"\1", text)
    return text.strip()


def extract_metadata(root: Node, fallback_canonical: str) -> tuple[str, str, str]:
    head = find_first(root, "head")
    title = ""
    description = ""
    canonical = fallback_canonical

    if head is not None:
        title_node = find_first(head, "title")
        if title_node is not None:
            title = normalize_ws(raw_text(title_node))
        for meta in find_all(head, "meta"):
            if meta.attrs.get("name", "").lower() == "description":
                description = normalize_ws(meta.attrs.get("content", ""))
                break
        for link in find_all(head, "link"):
            if link.attrs.get("rel", "").lower() == "canonical":
                href = link.attrs.get("href", "").strip()
                if href:
                    canonical = href
                break

    return title, description, canonical


def render_table(table: Node, canonical: str) -> str:
    headers: list[str] = []
    rows: list[list[str]] = []

    thead = find_first(table, "thead")
    if thead is not None:
        tr = find_first(thead, "tr")
        if tr is not None:
            headers = [
                render_inline_clean(cell, canonical).replace("|", "\\|")
                for cell in tr.children
                if cell.tag in ("th", "td")
            ]

    tbody = find_first(table, "tbody")
    row_container = tbody if tbody is not None else table
    for tr in find_all(row_container, "tr"):
        if thead is not None and tr in find_all(thead, "tr"):
            continue
        cells = [
            render_inline_clean(cell, canonical).replace("|", "\\|")
            for cell in tr.children
            if cell.tag in ("td", "th")
        ]
        if cells:
            rows.append(cells)

    if not headers and rows:
        headers = rows.pop(0)
    if not headers:
        return ""

    col_count = max(len(headers), *(len(r) for r in rows)) if rows else len(headers)
    headers = headers + [""] * (col_count - len(headers))
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * col_count) + " |",
    ]
    for row in rows:
        padded = row + [""] * (col_count - len(row))
        lines.append("| " + " | ".join(padded) + " |")
    return "\n".join(lines)


def render_pre(node: Node) -> str:
    code_node = find_first(node, "code")
    text = raw_text(code_node if code_node is not None else node)
    text = text.strip("\n")
    lang = ""
    for candidate in (code_node, node):
        if candidate is None:
            continue
        if candidate.attrs.get("data-lang", "").strip():
            lang = candidate.attrs["data-lang"].strip()
            break
        for cls in sorted(candidate.classes()):
            if cls.startswith("language-") and len(cls) > len("language-"):
                lang = cls[len("language-"):]
                break
        if lang:
            break
    fence = "````" if "```" in text else "```"
    return f"{fence}{lang}\n{text}\n{fence}"


def render_dl(node: Node, canonical: str) -> str:
    items: list[str] = []
    # Support both <div><dt>...</dt><dd>...</dd></div> and direct <dt>/<dd> siblings
    pending_dt: str | None = None
    for child in node.children:
        if is_skipped(child):
            continue
        if child.tag == "div":
            dt = find_first(child, "dt")
            dd = find_first(child, "dd")
            if dt is not None and dd is not None:
                k = render_inline_clean(dt, canonical)
                v = render_inline_clean(dd, canonical)
                items.append(f"- `{k}`: {v}")
        elif child.tag == "dt":
            pending_dt = render_inline_clean(child, canonical)
        elif child.tag == "dd" and pending_dt is not None:
            v = render_inline_clean(child, canonical)
            items.append(f"- `{pending_dt}`: {v}")
            pending_dt = None
    return "\n".join(items)


def render_list(node: Node, canonical: str) -> str:
    ordered = node.tag == "ol"
    classes = node.classes()
    lines: list[str] = []
    idx = 0

    for child in node.children:
        if child.tag != "li" or is_skipped(child):
            continue
        idx += 1
        prefix = f"{idx}. " if ordered else "- "

        if "verdict-list" in classes:
            mark_node = next(
                (c for c in child.children if c.has_class("verdict-mark")), None
            )
            strong_node = find_first(child, "strong")
            small_node = find_first(child, "small")
            mark = normalize_ws(raw_text(mark_node)) if mark_node else ""
            title = render_children_inline(strong_node, canonical) if strong_node else ""
            desc = render_inline_clean(small_node, canonical) if small_node else ""
            head = f"{mark} **{title}**".strip() if title else mark
            item = f"{head} — {desc}" if desc else head
            lines.append(f"{prefix}{item}")
            continue

        if "archive-list" in classes:
            code_node = next((c for c in child.children if c.tag == "code"), None)
            rest_parts = [
                render_inline(c, canonical)
                for c in child.children
                if c is not code_node
            ]
            rest = normalize_ws("".join(rest_parts))
            if code_node is not None:
                code_str = format_inline_code(raw_text(code_node))
                item = f"{code_str} — {rest}" if rest else code_str
            else:
                item = rest
            lines.append(f"{prefix}{item}")
            continue

        if "hairline-list" in classes:
            key_node = next(
                (c for c in child.children if c.has_class("hairline-key")), None
            )
            val_node = next(
                (c for c in child.children if c.has_class("hairline-val")), None
            )
            if key_node is not None and val_node is not None:
                k = render_inline_clean(key_node, canonical)
                v = render_inline_clean(val_node, canonical)
                lines.append(f"{prefix}**{k}:** {v}")
                continue

        if "spec-list" in classes:
            label_node = next(
                (c for c in child.children if c.has_class("spec-label")), None
            )
            if label_node is not None:
                label = render_inline_clean(label_node, canonical)
                rest = normalize_ws(
                    "".join(
                        render_inline(c, canonical)
                        for c in child.children
                        if c is not label_node
                    )
                )
                rest = re.sub(r" ([.,;:!?])(?=\s|$|[)\]])", r"\1", rest)
                lines.append(f"{prefix}**{label}:** {rest}")
                continue

        if "surface-list" in classes:
            span_node = next((c for c in child.children if c.tag == "span"), None)
            strong_node = next((c for c in child.children if c.tag == "strong"), None)
            p_node = next((c for c in child.children if c.tag == "p"), None)
            tag_label = render_inline_clean(span_node, canonical) if span_node else ""
            title = render_children_inline(strong_node, canonical) if strong_node else ""
            desc = render_inline_clean(p_node, canonical) if p_node else ""
            heading = f"{tag_label} — {title}" if tag_label and title else (title or tag_label)
            item = f"**{heading}:** {desc}" if desc else f"**{heading}**"
            lines.append(f"{prefix}{item}")
            continue

        h3_node = find_first(child, "h3")
        p_nodes = find_all(child, "p")
        if h3_node is not None and p_nodes:
            title = render_inline_clean(h3_node, canonical)
            body = " ".join(render_inline_clean(p, canonical) for p in p_nodes)
            lines.append(f"{prefix}**{title}:** {body}")
            continue

        text = render_inline_clean(child, canonical)
        if text:
            lines.append(f"{prefix}{text}")

    return "\n".join(lines)


def render_form(form: Node, canonical: str) -> str:
    method = form.attrs.get("method", "GET").upper()
    action = resolve_href(form.attrs.get("action", ""), canonical)

    blocks: list[str] = [f"**Form:** `{method} {action}`"]

    field_lines: list[str] = []

    # Collect hidden inputs directly under form
    for child in form.children:
        if is_skipped(child):
            continue
        if child.tag == "input" and child.attrs.get("type", "").lower() == "hidden":
            name = child.attrs.get("name", "")
            val = child.attrs.get("value", "")
            if name:
                field_lines.append(f"- `{name}` (hidden, value: `{val}`)")

    # Collect visible form fields
    for field_div in find_all(form, "div"):
        if is_skipped(field_div) or not field_div.has_class("form-field"):
            continue
        label_node = find_first(field_div, "label")
        label = render_inline_clean(label_node, canonical) if label_node else ""

        select_node = find_first(field_div, "select")
        if select_node is not None:
            name = select_node.attrs.get("name", "")
            opts: list[str] = []
            for opt in find_all(select_node, "option"):
                val = opt.attrs.get("value", "")
                text = normalize_ws(raw_text(opt))
                selected = " (default)" if "selected" in opt.attrs else ""
                opts.append(f"`{val}` — {text}{selected}")
            opt_summary = "; ".join(opts)
            field_lines.append(f"- `{name}` ({label}): {opt_summary}")
            continue

        input_node = find_first(field_div, "input")
        if input_node is not None:
            name = input_node.attrs.get("name", "")
            itype = input_node.attrs.get("type", "text")
            meta: list[str] = [f"type: `{itype}`"]
            if "required" in input_node.attrs:
                meta.append("required")
            if "maxlength" in input_node.attrs:
                meta.append(f"maxlength: {input_node.attrs['maxlength']}")
            field_lines.append(f"- `{name}` ({label}, {', '.join(meta)})")
            continue

        textarea_node = find_first(field_div, "textarea")
        if textarea_node is not None:
            name = textarea_node.attrs.get("name", "")
            meta = ["textarea"]
            if "required" in textarea_node.attrs:
                meta.append("required")
            if "maxlength" in textarea_node.attrs:
                meta.append(f"maxlength: {textarea_node.attrs['maxlength']}")
            field_lines.append(f"- `{name}` ({label}, {', '.join(meta)})")

    if field_lines:
        blocks.append("\n".join(field_lines))

    button = find_first(form, "button")
    if button is not None:
        btn_text = render_inline_clean(button, canonical)
        if btn_text:
            blocks.append(f"Submit: **{btn_text}**")

    for p in find_all(form, "p"):
        if not is_skipped(p):
            p_text = render_inline_clean(p, canonical)
            if p_text:
                blocks.append(p_text)

    return "\n\n".join(blocks)


def render_details(node: Node, canonical: str, in_faq: bool) -> str:
    blocks: list[str] = []
    summary = next((c for c in node.children if c.tag == "summary"), None)
    if summary is not None:
        stext = render_inline_clean(summary, canonical)
        if stext:
            blocks.append(f"### {stext}" if in_faq else f"**{stext}**")

    for child in node.children:
        if child is summary or is_skipped(child):
            continue
        blocks.extend(render_blocks(child, canonical, in_faq=in_faq))

    return "\n\n".join(b for b in blocks if b)


def render_blocks(node: Node, canonical: str, in_faq: bool = False) -> list[str]:
    if is_skipped(node):
        return []

    tag = node.tag
    classes = node.classes()

    if tag == "#text":
        text = normalize_ws(node.text)
        return [text] if text else []

    if tag in ("h1", "h2", "h3", "h4"):
        level = int(tag[1])
        text = render_inline_clean(node, canonical)
        return [f"{'#' * level} {text}"] if text else []

    if tag == "p":
        text = render_inline_clean(node, canonical)
        return [text] if text else []

    if tag == "pre":
        return [render_pre(node)]

    if tag == "table":
        rendered = render_table(node, canonical)
        return [rendered] if rendered else []

    if tag in ("ul", "ol"):
        rendered = render_list(node, canonical)
        return [rendered] if rendered else []

    if tag == "dl":
        rendered = render_dl(node, canonical)
        return [rendered] if rendered else []

    if tag == "details":
        rendered = render_details(node, canonical, in_faq=in_faq)
        return [rendered] if rendered else []

    if tag == "form":
        return [render_form(node, canonical)]

    if tag == "a":
        rendered = render_inline_clean(node, canonical)
        return [rendered] if rendered else []

    if tag == "nav" and "page-hero-nav" in classes:
        links = [
            render_inline_clean(a, canonical)
            for a in node.children
            if a.tag == "a" and not is_skipped(a)
        ]
        links = [lnk for lnk in links if lnk]
        return [f"Sections: {' · '.join(links)}"] if links else []

    if tag == "div" and (
        "hero-actions" in classes
        or "closing-actions" in classes
        or "section-links" in classes
        or "partner-cta" in classes
    ):
        links = [
            render_inline_clean(c, canonical)
            for c in node.children
            if c.tag == "a" and not is_skipped(c)
        ]
        links = [lnk for lnk in links if lnk]
        return [" · ".join(links)] if links else []

    if tag == "div" and "receipt-meta" in classes:
        parts = [
            render_inline_clean(c, canonical)
            for c in node.children
            if c.tag != "#text" and not is_skipped(c)
        ]
        parts = [p for p in parts if p]
        return [f"### {' · '.join(parts)}"] if parts else []

    if tag == "div" and "specimen-head" in classes:
        parts = [
            render_inline_clean(c, canonical)
            for c in node.children
            if c.tag != "#text" and not is_skipped(c)
        ]
        parts = [p for p in parts if p]
        if len(parts) == 2:
            return [f"### {parts[0].strip('*')} ({parts[1]})"]
        return [f"### {' · '.join(parts)}"] if parts else []

    if tag == "article" and "release" in classes:
        meta = next((c for c in node.children if c.has_class("release-meta")), None)
        change = next(
            (c for c in node.children if c.has_class("release-change")), None
        )
        m_txt = render_inline_clean(meta, canonical) if meta else ""
        c_txt = render_inline_clean(change, canonical) if change else ""
        if m_txt and c_txt:
            return [f"- {m_txt} — **{c_txt}**"]
        return [f"- {m_txt or c_txt}"] if (m_txt or c_txt) else []

    if tag == "article" and "partner-note" in classes:
        span = next((c for c in node.children if c.tag == "span"), None)
        h3 = next((c for c in node.children if c.tag == "h3"), None)
        p = next((c for c in node.children if c.tag == "p"), None)
        out: list[str] = []
        prefix = render_inline_clean(span, canonical) if span else ""
        title = render_inline_clean(h3, canonical) if h3 else ""
        if prefix and title:
            out.append(f"### {prefix}: {title}")
        elif title:
            out.append(f"### {title}")
        if p is not None:
            p_txt = render_inline_clean(p, canonical)
            if p_txt:
                out.append(p_txt)
        return out

    if tag == "span" and "status-note" in classes:
        text = render_inline_clean(node, canonical)
        return [f"*{text}*"] if text else []

    # Generic container traversal (section, div, article, main, etc.)
    child_in_faq = in_faq or ("faq-list" in classes)
    blocks: list[str] = []
    for child in node.children:
        blocks.extend(render_blocks(child, canonical, in_faq=child_in_faq))

    # Merge contiguous "- " release items into a single list block
    if tag == "div" and "archive-lineage" in classes and blocks:
        return ["\n".join(blocks)]

    return blocks


def compile_page(html_path: Path, canonical_fallback: str) -> str:
    html_source = html_path.read_text(encoding="utf-8")
    root = parse_html(html_source)
    title, description, canonical = extract_metadata(root, canonical_fallback)

    main = find_first(root, "main")
    if main is None:
        raise ValueError(f"No <main> element found in {html_path}")

    blocks = render_blocks(main, canonical)

    frontmatter = "\n".join(
        [
            "---",
            f"title: {json.dumps(title, ensure_ascii=False)}",
            f"description: {json.dumps(description, ensure_ascii=False)}",
            f"canonical: {json.dumps(canonical, ensure_ascii=False)}",
            f"source_html: {json.dumps(html_path.name, ensure_ascii=False)}",
            f"content_signal: {json.dumps(CONTENT_SIGNAL, ensure_ascii=False)}",
            "---",
        ]
    )

    body = "\n\n".join(b.strip() for b in blocks if b.strip())
    return f"{frontmatter}\n\n{body}\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compile canonical lapisa.io HTML pages into zero-cloaking .md mirrors."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check whether existing .md mirrors match HTML sources (exit non-zero if stale).",
    )
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parent.parent
    stale: list[str] = []

    for html_name, md_name, canonical in PAGES:
        html_path = repo_root / html_name
        md_path = repo_root / md_name
        if not html_path.exists():
            print(f"ERROR: Missing source HTML: {html_name}", file=sys.stderr)
            return 1

        compiled = compile_page(html_path, canonical)

        if args.check:
            if not md_path.exists():
                stale.append(f"{md_name} (missing)")
            else:
                existing = md_path.read_text(encoding="utf-8")
                if existing != compiled:
                    stale.append(f"{md_name} (out of date vs {html_name})")
        else:
            md_path.write_text(compiled, encoding="utf-8")

    if args.check:
        if stale:
            print("Stale Markdown mirrors detected:", file=sys.stderr)
            for item in stale:
                print(f"  - {item}", file=sys.stderr)
            print("Run `python3 scripts/build_md_mirrors.py` to regenerate.", file=sys.stderr)
            return 1
        print(f"OK: All {len(PAGES)} Markdown mirrors match their HTML sources.")
        return 0

    print(f"Generated {len(PAGES)} Markdown mirrors from canonical HTML sources.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

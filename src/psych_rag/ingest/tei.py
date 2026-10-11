"""Turn GROBID TEI XML into a structured paper.

Only the TEI <body> is read for sections. GROBID puts the bibliography (and
acknowledgements/annexes) in <back>, so references are excluded by construction.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path

from lxml import etree

NS = {"tei": "http://www.tei-c.org/ns/1.0"}


@dataclass
class Section:
    heading: str | None  # None when GROBID found text with no heading
    text: str


@dataclass
class ParsedPaper:
    title: str
    authors: list[str]
    year: int | None
    abstract: str
    sections: list[Section] = field(default_factory=list)


def slugify(filename: str, max_len: int = 80) -> str:
    """Stable, filesystem-safe id from a PDF filename; reused later as paper_id."""
    slug = re.sub(r"[^a-z0-9]+", "-", Path(filename).stem.lower()).strip("-")
    if len(slug) > max_len:
        slug = slug[:max_len].rsplit("-", 1)[0]
    return slug


def _text(el: etree._Element) -> str:
    """All text inside an element, whitespace-normalised."""
    return " ".join("".join(el.itertext()).split())


def parse_tei(xml: str | bytes) -> ParsedPaper:
    if isinstance(xml, str):
        xml = xml.encode()
    root = etree.fromstring(xml)

    title_el = root.find(".//tei:titleStmt/tei:title", NS)
    title = _text(title_el) if title_el is not None else ""

    authors = []
    for pers in root.iterfind(".//tei:sourceDesc//tei:analytic/tei:author/tei:persName", NS):
        name = " ".join(_text(part) for part in pers if _text(part))
        if name:
            authors.append(name)

    year = None
    date_el = root.find(".//tei:sourceDesc//tei:imprint/tei:date", NS)
    if date_el is None:
        date_el = root.find(".//tei:publicationStmt/tei:date", NS)
    if date_el is not None:
        match = re.match(r"\d{4}", date_el.get("when", "") or _text(date_el))
        year = int(match.group()) if match else None

    abstract = " ".join(
        _text(p) for p in root.iterfind(".//tei:profileDesc/tei:abstract//tei:p", NS)
    )

    sections = []
    for div in root.iterfind(".//tei:text/tei:body/tei:div", NS):
        head = div.find("tei:head", NS)
        paragraphs = [_text(p) for p in div if p.tag in (f"{{{NS['tei']}}}p", f"{{{NS['tei']}}}formula")]
        sections.append(
            Section(
                heading=_text(head) if head is not None else None,
                text="\n\n".join(p for p in paragraphs if p),
            )
        )

    return ParsedPaper(title=title, authors=authors, year=year, abstract=abstract, sections=sections)

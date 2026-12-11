"""Fetch and parse RSS 2.0 / Atom feeds with the standard library only."""

import html
import re
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

from .config import ENTITY_PATTERNS, TAG_TEXT_CHARS, TIMEOUT_SECONDS, TOPIC_PATTERNS, USER_AGENT

ATOM = "{http://www.w3.org/2005/Atom}"
TAG_RE = re.compile(r"<[^>]+>")
SPACE_RE = re.compile(r"\s+")
POINTS_RE = re.compile(r"\bPoints:\s*(\d+)")
COMMENTS_RE = re.compile(r"#\s*Comments:\s*(\d+)")


@dataclass
class Item:
    source: str
    title: str
    url: str
    summary: str = ""
    topics: list[str] = field(default_factory=list)
    entities: list[str] = field(default_factory=list)
    points: int | None = None      # engagement, where the feed reports it (Hacker News)
    comments: int | None = None
    score: float = 0.0


def clean(text: str | None) -> str:
    """Strip HTML tags and entities, collapse whitespace."""
    if not text:
        return ""
    text = html.unescape(TAG_RE.sub(" ", text))
    return SPACE_RE.sub(" ", text).strip()


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
        return resp.read()


def _engagement(item: Item) -> Item:
    if m := POINTS_RE.search(item.summary):
        item.points = int(m.group(1))
    if m := COMMENTS_RE.search(item.summary):
        item.comments = int(m.group(1))
    return item


def parse(xml_bytes: bytes, source: str) -> list[Item]:
    """Parse RSS 2.0 or Atom into Items."""
    # Feeds never need DTD entities; refusing them blocks entity-expansion tricks.
    if b"<!ENTITY" in xml_bytes:
        raise ValueError(f"{source}: feed declares XML entities, refusing to parse")
    root = ET.fromstring(xml_bytes)
    items: list[Item] = []

    for node in root.iter("item"):  # RSS 2.0
        title = clean(node.findtext("title"))
        url = (node.findtext("link") or "").strip()
        summary = clean(node.findtext("description"))
        if title and url:
            items.append(_engagement(Item(source, title, url, summary)))

    for node in root.iter(f"{ATOM}entry"):  # Atom
        title = clean(node.findtext(f"{ATOM}title"))
        url = ""
        for link in node.findall(f"{ATOM}link"):
            if link.get("rel", "alternate") == "alternate":
                url = link.get("href", "").strip()
                break
        summary = clean(node.findtext(f"{ATOM}summary") or node.findtext(f"{ATOM}content"))
        if title and url:
            items.append(_engagement(Item(source, title, url, summary)))

    return items


def tag(item: Item) -> Item:
    text = f"{item.title} {item.summary[:TAG_TEXT_CHARS]}"
    item.topics = [label for label, rx in TOPIC_PATTERNS.items() if rx.search(text)]
    item.entities = [label for label, rx in ENTITY_PATTERNS.items() if rx.search(text)]
    return item


def select(items: list[Item], max_items: int, require_topic: bool) -> list[Item]:
    """Tag items. Filtered sources keep their best matches; others keep feed order (newest first)."""
    tagged = [tag(i) for i in items]
    if require_topic:
        tagged = [i for i in tagged if i.topics]
        tagged.sort(key=lambda i: len(i.topics), reverse=True)  # stable: ties keep feed order
    return tagged[:max_items]

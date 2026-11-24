from __future__ import annotations

import hashlib
import html
import html
import re
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

from scripts.run_library import load_run
from scripts.run_library_web import WARNING, build, render


ROOT = Path(__file__).resolve().parents[1]


class TextCollector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        self.parts.append(data)


class ParagraphCollector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.current = None
        self.values = {}

    def handle_starttag(self, tag, attrs):
        if tag == "p":
            attrs = dict(attrs)
            if attrs.get("id"):
                self.current = attrs["id"]
                self.values[self.current] = ""

    def handle_endtag(self, tag):
        if tag == "p":
            self.current = None

    def handle_data(self, data):
        if self.current:
            self.values[self.current] += data


class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag in {"a", "link"} and attrs.get("href"):
            self.links.append(attrs["href"])


class PreCollector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.values, self.current = [], None

    def handle_starttag(self, tag, attrs):
        if tag == "pre":
            self.current = ""

    def handle_endtag(self, tag):
        if tag == "pre" and self.current is not None:
            self.values.append(self.current)
            self.current = None

    def handle_data(self, data):
        if self.current is not None:
            self.current += data


class RunLibraryWebTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = ROOT / "process" / "runs" / "ask-002"
        cls.archive_before = hashlib.sha256((cls.source / "ARCHIVE.json").read_bytes()).hexdigest()
        cls.model = load_run(cls.source)
        cls.input_hashes = dict(cls.model["archive"]["files"])
        cls.input_hashes.update(cls.model["archive"]["generated"])
        cls.pages = render(cls.model)

    def test_every_ballot_and_brief_is_visible_as_literal_text(self):
        for actor in self.model["roster"]:
            path = f"runs/ask-002/justices/{actor}.html"
            self.assertIn(path, self.pages)
            page = self.pages[path]
            parser = ParagraphCollector()
            parser.feed(page)
            for event in (self.model["ballots"][actor], self.model["briefs"][actor]):
                body = event["body"]
                original = body.get("rationale", body.get("text", ""))
                prefix = "vote" if event is self.model["ballots"][actor] else "brief"
                for index, paragraph in enumerate(original.split("\n\n")):
                    self.assertEqual(parser.values[f"{prefix}-{index}"], paragraph)
            self.assertIn(WARNING, page)

    def test_every_linked_citation_returns_to_its_exact_paired_passage(self):
        checked = 0
        for actor in self.model["roster"]:
            page = self.pages[f"runs/ask-002/justices/{actor}.html"]
            for paragraph, content in re.findall(r'<p id="((?:vote|brief)-\d+)">(.*?)</p>', page, re.S):
                links = LinkCollector()
                links.feed(content)
                for href in links.links:
                    match = re.fullmatch(r"../(timeline|research)\.html#([SR]\d+)", href)
                    if not match:
                        continue
                    destination, reference = match.groups()
                    target = self.pages[f"runs/ask-002/{destination}.html"]
                    article = re.search(r'<article(?: class="event")? id="' + reference + r'">(.*?)</article>', target, re.S)
                    self.assertIsNotNone(article, reference)
                    self.assertIn(f'href="justices/{actor}.html#{paragraph}"', article.group(1),
                                  f"Missing return from {reference} to {actor}/{paragraph}")
                    checked += 1
        self.assertGreater(checked, 18)

    def test_exact_research_spans_and_prompts_are_rendered(self):
        research_page = self.pages["runs/ask-002/research.html"]
        for ident, item in self.model["research"].items():
            self.assertIn(html.escape(item["text"], quote=True), research_page, ident)
        for stage, item in self.model["stages"].items():
            page = self.pages[f"runs/ask-002/stages/{stage}.html"]
            self.assertIn(html.escape(item["prompt"], quote=True), page, stage)
            self.assertIn(html.escape(str(item.get("event_join_rule", "not recorded")), quote=True), page, stage)
            for event_id in item.get("event_ids", []):
                self.assertIn(f'href="stages/{stage}.html"', self.pages["runs/ask-002/timeline.html"], f"missing reverse stage link for S{event_id}")
        overview = self.pages["runs/ask-002/index.html"]
        print_page = self.pages['runs/ask-002/print-all.html']
        self.assertIn(html.escape(self.model['status']['question'], quote=True), print_page)
        self.assertIn('Citation appendix', print_page)
        for actor in self.model['roster']:
            self.assertIn('Ballot S' + str(self.model['ballots'][actor]['id']), print_page)
            self.assertIn('brief S' + str(self.model['briefs'][actor]['id']), print_page)
        for item in self.model['research'].values():
            self.assertIn(html.escape(item['text'], quote=True), print_page)
        candidate_texts = PreCollector()
        candidate_texts.feed(overview)
        for candidate_id, event in self.model["candidates"].items():
            original = event["body"].get("answer", event["body"].get("text", ""))
            self.assertIn(original, candidate_texts.values, candidate_id)

    def test_escaped_untrusted_text_and_exact_citation_link_label(self):
        mini = {
            "run_id": "fixture", "root": self.source, "roster": ["x"],
            "events": [{"id": "65", "actor": "x", "phase": "brief", "round": 3, "channel": "public", "kind": "candidate", "body": {"text": "OK"}}],
            "ballots": {"x": {"id": "84", "body": {"rationale": 'Literal <script>alert(1)</script> [S65]'}}},
            "briefs": {"x": {"id": "89", "body": {"kind": "winning", "text": "Brief [R404]"}}},
            "candidates": {}, "research": {}, "stages": {}, "archive": {}, "result": {"tally": {"author": "x", "answer": "answer-x", "counts": {}}},
            "status": {}, "integrity": {}, "source_commit": None,
        }
        page = render(mini)["runs/fixture/justices/x.html"]
        self.assertIn("Literal &lt;script&gt;alert(1)&lt;/script&gt;", page)
        self.assertNotIn("<script>", page)
        self.assertIn('>S65</a>]', page)
        self.assertIn('aria-label="Unresolved reference: [R404]"', page)
        ambiguous = dict(mini)
        ambiguous['briefs'] = {'x': {'id': '89', 'body': {'kind': 'winning', 'text': 'Keep [S65\ufffdS66] literal.'}}}
        ambiguous_page = render(ambiguous)['runs/fixture/justices/x.html']
        self.assertIn('aria-label="Unresolved reference: [S65\ufffdS66]"', ambiguous_page)
        self.assertIn('>[S65\ufffdS66]</span>', ambiguous_page)
        for field, value in (("run_id", "../escape"), ("actor", "../escape"), ("stage", "../escape")):
            unsafe = dict(mini)
            unsafe["roster"] = list(mini["roster"])
            unsafe["ballots"] = dict(mini["ballots"])
            unsafe["briefs"] = dict(mini["briefs"])
            unsafe["stages"] = dict(mini["stages"])
            if field == "run_id":
                unsafe["run_id"] = value
            elif field == "actor":
                unsafe["roster"] = [value]
            else:
                unsafe["stages"] = {value: {}}
            with self.assertRaises(ValueError, msg=field):
                render(unsafe)
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            parent = Path(tmp)
            sentinel = parent / "outside-sentinel.txt"
            sentinel.write_text("preserve", encoding="utf-8")
            unsafe = dict(mini)
            unsafe["run_id"] = "../escape"
            with self.assertRaises(ValueError):
                build(unsafe, parent / "edition")
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve")
            with self.assertRaises(ValueError):
                build(mini, ROOT.parent / "reader-outside-project")
            with self.assertRaisesRegex(ValueError, "parent traversal"):
                build(mini, parent / "unused" / ".." / "escape")
            self.assertFalse((parent / "escape").exists())
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve")

    def test_static_routes_have_local_assets_and_no_remote_code(self):
        for rel, page in self.pages.items():
            self.assertNotRegex(page, r"(?i)<script|\bonclick=|@import\s+url")
            for ref in re.findall(r'(?:href|src)="([^"]+)"', page):
                self.assertFalse(ref.startswith(("http:", "https:", "//", "data:")), (rel, ref))
        self.assertIn("timeline.html", self.pages["runs/ask-002/index.html"])
        self.assertIn("raw/", self.pages["runs/ask-002/stages/argument-1-builders.html"])
        self.assertIn("runs/ask-002/print-all.html", self.pages)
        self.assertIn("process-records/index.html", self.pages)

    def test_fresh_build_hashes_and_source_immutability(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            target = Path(tmp) / "edition"
            manifest = build(self.model, target)
            self.assertTrue((target / "index.html").is_file())
            self.assertTrue((target / "build-manifest.json").is_file())
            for rel, digest in manifest["rendered_sha256"].items():
                self.assertEqual(hashlib.sha256((target / rel).read_bytes()).hexdigest(), digest)
            html_routes = {}
            for path in target.rglob("*.html"):
                parser = LinkCollector()
                parser.feed(path.read_text(encoding="utf-8"))
                html_routes[path.resolve()] = parser.ids
            for page, ids in html_routes.items():
                parser = LinkCollector()
                parser.feed(page.read_text(encoding="utf-8"))
                for href in parser.links:
                    path_part, _, fragment = href.partition("#")
                    linked = (page.parent / path_part).resolve() if path_part else page
                    self.assertTrue(linked.is_file(), f"missing route from {page.relative_to(target)}: {href}")
                    if fragment and linked.suffix == ".html":
                        self.assertIn(fragment, html_routes.get(linked, set()), f"missing anchor from {page.relative_to(target)}: {href}")
            for stage in self.model["stages"]:
                original = self.source / "stages" / stage
                copied = target / "runs" / "ask-002" / "raw" / stage
                for source_file in original.rglob("*.json"):
                    self.assertEqual((copied / source_file.relative_to(original)).read_bytes(), source_file.read_bytes())
            with self.assertRaises(FileExistsError):
                build(self.model, target)
        self.assertEqual(self.archive_before, hashlib.sha256((self.source / "ARCHIVE.json").read_bytes()).hexdigest())
        for rel, expected in self.input_hashes.items():
            self.assertEqual(hashlib.sha256((self.source / Path(rel)).read_bytes()).hexdigest(), expected, rel)


if __name__ == "__main__":
    unittest.main()

"""Coordinator-owned evidence index for captured UTF-8 text and common packets.

The trusted coordinator assigns release scopes and supplies retrieval and extraction
callbacks. This module makes no provider calls and provides no worker isolation.
Source offsets count Unicode code points in the exact decoded capture, with an
exclusive end. Exact spans establish traceability, not truth or human verification.
"""

from collections.abc import Callable, Iterable
from dataclasses import asdict, dataclass
from hashlib import sha256
from itertools import islice
import json
from urllib.parse import urlsplit, urlunsplit


COVERAGE_CATEGORIES = (
    'support', 'counterevidence', 'rival_explanation', 'authority',
    'context', 'affected_group', 'qualification', 'currency', 'contradiction',
)
READ_SCOPES = frozenset({'snippet', 'abstract', 'partial_text', 'full_text'})
PROTECTED_CATEGORIES = frozenset({'counterevidence', 'rival_explanation', 'qualification', 'contradiction'})


def _json_bytes(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')


def _fingerprint(value):
    return sha256(_json_bytes(value)).hexdigest()


def _label(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{name} must be a nonempty string')
    value.encode('utf-8')


def normalize_url(url: str) -> str:
    """Fold scheme and DNS case, remove the fragment, and preserve path and query."""
    _label(url, 'URL')
    if any(character.isspace() or ord(character) < 32 for character in url) or '\\' in url:
        raise ValueError('source URL contains an invalid character')
    parts = urlsplit(url)
    if parts.scheme not in {'http', 'https'} or not parts.hostname or '@' in parts.netloc:
        raise ValueError('source URL must be HTTP(S) with no user information')
    # Validate the port without rewriting explicit ports, percent escapes or host aliases.
    _ = parts.port
    if parts.netloc.startswith('['):
        boundary = parts.netloc.index(']') + 1
        authority, suffix = parts.netloc[:boundary], parts.netloc[boundary:]
    else:
        host, colon, port = parts.netloc.partition(':')
        authority = host.lower() if host.isascii() else host
        suffix = colon + port
    if suffix and not (suffix.startswith(':') and suffix[1:].isascii() and suffix[1:].isdigit()):
        raise ValueError('source URL has an invalid port')
    return urlunsplit((parts.scheme, authority + suffix, parts.path, parts.query, ''))


@dataclass(frozen=True)
class SourceDocument:
    url: str
    version: str
    content: bytes
    read_scope: str
    accessed_at: str
    access_scope: str
    dependencies: tuple[str, ...] = ()
    title: str = ''
    expected_sha256: str | None = None

    def __post_init__(self):
        normalize_url(self.url)
        _label(self.version, 'source version')
        _label(self.accessed_at, 'source access time')
        _label(self.access_scope, 'access scope')
        if self.read_scope not in READ_SCOPES or type(self.content) is not bytes or not self.content:
            raise ValueError('source must have a known read scope and nonempty immutable UTF-8 bytes')
        self.content.decode('utf-8')
        if not isinstance(self.title, str):
            raise ValueError('source title must be text')
        self.title.encode('utf-8')
        if not isinstance(self.dependencies, tuple):
            raise ValueError('dependencies must be an immutable tuple')
        for dependency in self.dependencies:
            _label(dependency, 'source dependency')
        if self.expected_sha256 is not None and self.expected_sha256 != self.sha256:
            raise ValueError('source hash differs from the expected capture')

    @property
    def sha256(self):
        return sha256(self.content).hexdigest()

    @property
    def source_id(self):
        return _fingerprint([normalize_url(self.url), self.version, self.read_scope, self.sha256])

    @property
    def text(self):
        return self.content.decode('utf-8')

    def provenance(self):
        return {
            'source_id': self.source_id, 'url': self.url, 'normalized_url': normalize_url(self.url),
            'version': self.version, 'sha256': self.sha256, 'read_scope': self.read_scope,
            'accessed_at': self.accessed_at, 'dependencies': list(self.dependencies), 'title': self.title,
        }

    def to_document(self):
        return {**self.provenance(), 'content': self.text, 'access_scope': self.access_scope}

    @classmethod
    def from_document(cls, document: dict, *, access_scope: str):
        if document['access_scope'] != access_scope:
            raise ValueError('source unavailable in this access scope')
        source = cls(document['url'], document['version'], document['content'].encode('utf-8'),
                     document['read_scope'], document['accessed_at'], access_scope,
                     tuple(document['dependencies']), document['title'], document['sha256'])
        if source.to_document() != document:
            raise ValueError('source provenance differs from the captured source')
        return source


@dataclass(frozen=True)
class ExtractionContract:
    version: str
    fields: tuple[str, ...] = ()
    instructions: str = ''

    def __post_init__(self):
        _label(self.version, 'extraction contract version')
        if not isinstance(self.fields, tuple) or not isinstance(self.instructions, str):
            raise ValueError('contract requires an immutable field tuple and text instructions')
        for name in self.fields:
            _label(name, 'extraction field')
        if len(set(self.fields)) != len(self.fields):
            raise ValueError('duplicate fields in extraction contract')
        self.instructions.encode('utf-8')

    def cache_key(self, source: SourceDocument, access_scope: str):
        if access_scope != source.access_scope:
            raise ValueError('source unavailable in this access scope')
        return _fingerprint([source.source_id, self.version, self.fields, self.instructions, access_scope])


@dataclass(frozen=True)
class EvidenceSpan:
    start: int
    end: int
    text: str
    category: str
    locator: str
    required: bool = False
    uncertain: bool = False
    fields: tuple[tuple[str, str], ...] = ()

    def validate(self, source_text: str, contract: ExtractionContract):
        if (type(self.start) is not int or type(self.end) is not int
                or not 0 <= self.start < self.end <= len(source_text)
                or source_text[self.start:self.end] != self.text or not self.text.strip()):
            raise ValueError('extraction text or offsets differ from the captured source')
        if self.category not in COVERAGE_CATEGORIES:
            raise ValueError('unknown evidence category')
        _label(self.locator, 'span locator')
        if type(self.required) is not bool or type(self.uncertain) is not bool:
            raise ValueError('span flags must be booleans')
        if not isinstance(self.fields, tuple):
            raise ValueError('span fields must be an immutable tuple')
        seen = set()
        for pair in self.fields:
            if not isinstance(pair, tuple) or len(pair) != 2:
                raise ValueError('span fields require immutable (name, value) pairs')
            name, value = pair
            if name not in contract.fields or name in seen:
                raise ValueError('undeclared or duplicate span field')
            _label(value, 'span field value')
            if value not in self.text:
                raise ValueError('span field value must occur in the supporting passage')
            seen.add(name)


Extractor = Callable[[SourceDocument, ExtractionContract], Iterable[EvidenceSpan]]
Retriever = Callable[[str], Iterable[SourceDocument]]


class EvidenceIndex:
    """In-memory exact-scope corpus and extraction cache for one coordinator."""

    def __init__(self):
        self._sources = {}
        self._extractions = {}

    def add_source(self, source: SourceDocument) -> str:
        if not isinstance(source, SourceDocument):
            raise ValueError('source must be a SourceDocument')
        source_id = source.source_id
        # Repeat captures refresh provenance without changing source identity or offsets.
        self._sources[source.access_scope, source_id] = source
        return source_id

    def extract(self, source_id: str, contract: ExtractionContract, access_scope: str,
                extractor: Extractor) -> tuple[EvidenceSpan, ...]:
        source = self._sources.get((access_scope, source_id))
        if source is None:
            raise ValueError('source unavailable in this access scope')
        key = (access_scope, source_id, contract.cache_key(source, access_scope))
        if key not in self._extractions:
            source_text = source.text
            spans = tuple(extractor(source, contract))
            for span in spans:
                if not isinstance(span, EvidenceSpan):
                    raise ValueError('extractor must return EvidenceSpan values')
                span.validate(source_text, contract)
            self._extractions[key] = (contract, tuple(sorted(set(spans), key=lambda span: (
                span.start, span.end, span.category, span.locator, span.required, span.uncertain, span.fields,
            ))))
        return self._extractions[key][1]

    def to_document(self, access_scope: str) -> dict:
        """Export only the requested scope for coordinator storage, including exact text."""
        _label(access_scope, 'access scope')
        body = {
            'schema': 'chamber-evidence-index-v1', 'access_scope': access_scope,
            'sources': [source.to_document() for (scope, _), source in sorted(self._sources.items())
                        if scope == access_scope],
            'extractions': [
                {'source_id': source_id, 'cache_key': cache_key, 'contract': asdict(contract),
                 'spans': [asdict(span) for span in spans]}
                for (scope, source_id, cache_key), (contract, spans) in sorted(self._extractions.items())
                if scope == access_scope
            ],
        }
        # Use JSON arrays in the returned object as well as in the serialized snapshot.
        return {**json.loads(_json_bytes(body)), 'sha256': _fingerprint(body)}

    @classmethod
    def from_document(cls, document: dict, *, access_scope: str):
        """Validate a scoped snapshot and recheck every stored span against its source."""
        _label(access_scope, 'access scope')
        try:
            body = {key: value for key, value in document.items() if key != 'sha256'}
            if (body['schema'] != 'chamber-evidence-index-v1' or body['access_scope'] != access_scope
                    or document['sha256'] != _fingerprint(body)):
                raise ValueError('evidence snapshot scope, schema or hash differs')
            index = cls()
            for source in body['sources']:
                index.add_source(SourceDocument.from_document(source, access_scope=access_scope))
            for extraction in body['extractions']:
                spec = extraction['contract']
                contract = ExtractionContract(spec['version'], tuple(spec['fields']), spec['instructions'])
                spans = [EvidenceSpan(**{**value, 'fields': tuple(tuple(pair) for pair in value['fields'])})
                         for value in extraction['spans']]
                index.extract(extraction['source_id'], contract, access_scope, lambda _source, _contract: spans)
            if index.to_document(access_scope) != document:
                raise ValueError('evidence snapshot has duplicate or inconsistent records')
        except (AttributeError, KeyError, TypeError) as exc:
            raise ValueError('malformed evidence snapshot') from exc
        return index

    def _entries(self, access_scope, contract=None):
        _label(access_scope, 'access scope')
        for (scope, source_id, cache_key), (stored_contract, spans) in sorted(self._extractions.items()):
            if scope == access_scope and (contract is None or contract == stored_contract):
                for span in spans:
                    fields = dict(span.fields)
                    entry = {
                        'source_id': source_id, 'extraction_key': cache_key,
                        'start': span.start, 'end': span.end, 'text': span.text, 'locator': span.locator,
                        'category': span.category, 'required': span.required, 'uncertain': span.uncertain,
                        'fields': fields, 'missing_fields': [name for name in stored_contract.fields if name not in fields],
                    }
                    yield {'span_id': _fingerprint(entry), **entry}

    def coverage(self, access_scope: str, *, contract: ExtractionContract | None = None) -> dict:
        entries = list(self._entries(access_scope, contract))
        counts = {category: 0 for category in COVERAGE_CATEGORIES}
        for entry in entries:
            counts[entry['category']] += 1
        indexed = {entry['source_id'] for entry in entries}
        return {
            'span_counts': counts,
            'gaps': [category for category, count in counts.items() if count == 0],
            'unindexed_source_ids': sorted(source_id for scope, source_id in self._sources
                                           if scope == access_scope and source_id not in indexed),
            'uncertain_span_ids': [entry['span_id'] for entry in entries if entry['uncertain']],
            'unresolved_contradiction_ids': [entry['span_id'] for entry in entries
                                              if entry['category'] == 'contradiction'],
        }

    def fill_gaps(self, access_scope: str, contract: ExtractionContract, retrieve: Retriever,
                  extractor: Extractor, *, max_queries: int, max_documents: int) -> dict:
        """Pass each uncovered category once to a bounded coordinator retrieval callback."""
        if any(type(bound) is not int or bound < 0 for bound in (max_queries, max_documents)):
            raise ValueError('research bounds must be nonnegative integers')
        attempts = []
        examined = 0
        queried = set()
        while len(attempts) < max_queries and examined < max_documents:
            gap = next((gap for gap in self.coverage(access_scope, contract=contract)['gaps']
                        if gap not in queried), None)
            if gap is None:
                break
            queried.add(gap)
            attempt = {'gap': gap, 'source_ids': [], 'status': 'no_sources'}
            attempts.append(attempt)
            try:
                for source in islice(retrieve(gap), max_documents - examined):
                    examined += 1
                    if not isinstance(source, SourceDocument) or source.access_scope != access_scope:
                        raise ValueError('retrieval returned a source outside the requested scope')
                    source_id = self.add_source(source)
                    attempt['source_ids'].append(source_id)
                    spans = self.extract(source_id, contract, access_scope, extractor)
                    if spans:
                        attempt['status'] = 'indexed'
                    elif attempt['status'] == 'no_sources':
                        attempt['status'] = 'no_spans'
            except (OSError, ValueError) as exc:
                attempt.update(status='failed', error_type=type(exc).__name__)
        return {'attempts': attempts, 'documents_examined': examined,
                'query_limit_reached': len(attempts) == max_queries,
                'document_limit_reached': examined == max_documents,
                'coverage': self.coverage(access_scope, contract=contract)}

    def phase_packet(self, phase: str, access_scope: str, *, categories: Iterable[str] | None = None,
                     max_bytes: int | None = None, contract: ExtractionContract | None = None) -> dict:
        """Freeze shared exact passages and an explicit manifest under a UTF-8 byte limit."""
        _label(phase, 'phase')
        selected = set(COVERAGE_CATEGORIES if categories is None else categories)
        if not selected <= set(COVERAGE_CATEGORIES):
            raise ValueError('unknown phase evidence category')
        if max_bytes is not None and (type(max_bytes) is not int or max_bytes <= 0):
            raise ValueError('packet byte limit must be a positive integer')
        entries = list(self._entries(access_scope, contract))
        coverage = self.coverage(access_scope, contract=contract)
        included, omitted = [], []
        for entry in entries:
            protected = entry['required'] or entry['uncertain'] or entry['category'] in PROTECTED_CATEGORIES
            if protected or entry['category'] in selected:
                included.append((entry, protected))
                continue
            omitted.append((entry, 'outside_selected_categories'))

        def assemble():
            spans = [entry for entry, _ in included]
            source_ids = sorted({entry['source_id'] for entry in spans})
            body = {
                'schema': 'chamber-evidence-packet-v1', 'phase': phase, 'offset_unit': 'unicode_code_point',
                'sources': [self._sources[access_scope, source_id].provenance() for source_id in source_ids],
                'spans': spans, 'coverage': coverage,
                'manifest': {
                    'categories': sorted(selected),
                    'included': [entry['span_id'] for entry in spans],
                    'omitted': [{'span_id': entry['span_id'], 'source_id': entry['source_id'], 'reason': reason}
                                for entry, reason in sorted(omitted, key=lambda item: item[0]['span_id'])],
                    'sources_without_included_spans': sorted(
                        source_id for scope, source_id in self._sources
                        if scope == access_scope and source_id not in source_ids),
                },
            }
            return {**body, 'sha256': _fingerprint(body)}

        packet = assemble()
        for index in reversed(range(len(included))):
            if max_bytes is None or len(_json_bytes(packet)) <= max_bytes:
                return packet
            if not included[index][1]:
                entry, _ = included.pop(index)
                omitted.append((entry, 'packet_byte_limit'))
                packet = assemble()
        if max_bytes is not None and len(_json_bytes(packet)) > max_bytes:
            raise ValueError('packet byte limit cannot fit protected evidence and the manifest')
        return packet

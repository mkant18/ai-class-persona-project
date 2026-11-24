"""Coordinator-side brokered research for chamber_ask (stdlib only, keyless public endpoints).

Trust boundary: this runs in the coordinator process, never in a worker. Clerks only supply
query strings; results are RAW excerpts (title, URL, date, text) admitted identically to every
participant as a common packet. Excerpts are unverified, not full text, and not
human-dispositioned; a missing result means not found, not absent. Only http(s) URLs to
domain names resolving entirely to public addresses are fetched. Connections are pinned to
those addresses, with original-host TLS verification; proxies and redirects are not used.
The generic User-Agent carries no operator contact
details. Every query, per-method failure and exclusion (with reason) is logged.

Methods (default set): scholarly = openalex, crossref, arxiv, europepmc;
reference = wikipedia, wikinews; live news = bing_news, global_news (8 regional editions),
legal_news (curated legal outlets), hackernews; official = federal_register, gov_web (.gov);
general = bing_web, research_orgs (think tanks, bar bodies). Opt-in: web (DuckDuckGo, blocked by
bot challenges), gdelt (accurate but ~5.5 s per query), semanticscholar (keyless tier throttles).

Accuracy rules: hits whose title+text share too few of the query's content terms are excluded
(low relevance); page text is cut to the window that best matches the query, and cookie/paywall
boilerplate falls back to the feed snippet; duplicates are found by canonical URL and title;
admission is round-robin across methods so news is not crowded out by papers.

Adding a research method: write fn(query) -> [dict(source, title, url, date, excerpt, kind)] and
decorate it with @method("name") here, or drop a .py file in scripts/research_methods/ (imported
by load_plugins(); a plugin is coordinator code, so review it like any script). Select methods
with chamber_ask --research-methods a,b. A method that raises is logged and skipped; excerpts
must be raw source text, never model-written summaries.
"""
import importlib.util
import http.client
import ipaddress
import json
import re
import socket
import threading
import time
import urllib.error
import urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from html import unescape
from html.parser import HTMLParser
from itertools import zip_longest
from pathlib import Path

UA = 'chamber-research/0.1 (research project)'
TIMEOUT, MAX_BYTES, EXCERPT, MAX_ITEMS, PER_QUERY, MIN_RELEVANCE = 20, 400_000, 1000, 60, 6, 0.3
STOP = frozenset('the a an of and or in on for to with by at from is are was were be as it its this that these those how what which who '
                 'when where why do does did can could should would will may might into than then there their they them about over '
                 'under between after before during per vs via not no more most'.split())
BOILERPLATE = re.compile(r'enable javascript|cookies? (policy|settings|consent)|we use cookies|subscribe to (continue|read)|access denied|'
                         r'captcha|verify you are human|are you a robot|sign in to (continue|read)|accept all', re.I)
TRACKING = re.compile(r'^(utm_|fbclid|gclid|ocid|ref$|cmpid|mc_)', re.I)


def _get(url, data=None, timeout=TIMEOUT):
    if not _safe_url(url):
        raise ValueError('unsafe research URL')
    parsed = urllib.parse.urlsplit(url)
    host = parsed.hostname.rstrip('.').encode('idna').decode('ascii').lower()
    port = parsed.port or (443 if parsed.scheme == 'https' else 80)
    for attempt in range(3):  # retry transient throttling/outages with backoff
        try:
            addresses = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM, proto=socket.IPPROTO_TCP)
            if not addresses or any(not _public_address(row[4][0]) for row in addresses):
                raise ValueError('research host must resolve only to public addresses')
            connection_type = http.client.HTTPSConnection if parsed.scheme == 'https' else http.client.HTTPConnection
            connection = connection_type(host, port, timeout=timeout)
            # Keep Host and TLS hostname verification while connecting the validated
            # numeric sockaddr directly. No DNS rebinding or ambient proxy routing.
            connection._create_connection = lambda *args, **kwargs: _connect_public(addresses, timeout)
            try:
                path = urllib.parse.urlunsplit(('', '', parsed.path or '/', parsed.query, ''))
                headers = {'User-Agent': UA, 'Connection': 'close'}
                if data is not None:
                    headers['Content-Type'] = 'application/x-www-form-urlencoded'
                connection.request('POST' if data is not None else 'GET', path, body=data, headers=headers)
                with connection.getresponse() as response:
                    if not 200 <= response.status < 300:
                        raise urllib.error.HTTPError(url, response.status, response.reason, response.headers, None)
                    return response.read(MAX_BYTES).decode(response.headers.get_content_charset() or 'utf-8', 'replace')
            finally:
                connection.close()
        except urllib.error.HTTPError as exc:
            exc.close()
            if exc.code not in (429, 500, 502, 503) or attempt == 2:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError('unreachable')


def _safe_url(url):
    """Cheap syntax gate; _get also resolves and pins every actual connection."""
    if not isinstance(url, str) or any(ord(char) <= 32 or ord(char) == 127 for char in url):
        return False
    try:
        parsed = urllib.parse.urlsplit(url)
        host = (parsed.hostname or '').rstrip('.').encode('idna').decode('ascii').lower()
        labels = host.split('.')
        return (parsed.scheme in ('http', 'https') and parsed.username is None and parsed.password is None
                and (parsed.port is None or 1 <= parsed.port <= 65535)
                and len(host) <= 253 and len(labels) >= 2
                and labels[-1] not in {'localhost', 'local', 'internal'}
                and not all(label.isdecimal() for label in labels)
                and all(re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?', label) for label in labels))
    except (ValueError, UnicodeError):
        return False


def _public_address(value):
    address = ipaddress.ip_address(value)
    return address.is_global and not address.is_multicast and not address.is_reserved


def _connect_public(addresses, timeout):
    last_error = None
    for family, kind, protocol, _, address in addresses:
        sock = None
        try:
            sock = socket.socket(family, kind, protocol)
            sock.settimeout(timeout)
            sock.connect(address)
            return sock
        except OSError as exc:
            if sock is not None:
                sock.close()
            last_error = exc
    raise last_error or OSError('no public research address available')


def _canon(url):
    p = urllib.parse.urlparse((url or '').strip())
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query) if not TRACKING.match(k)]
    host = (p.hostname or '').removeprefix('www.')
    return urllib.parse.urlunparse(('https' if p.scheme == 'http' else p.scheme, host, p.path.rstrip('/'), '', urllib.parse.urlencode(q), '')).lower()


def _title_key(title):
    return re.sub(r'[^a-z0-9]+', '', (title or '').lower())[:80]


def terms(q):
    return {w for w in re.findall(r'[a-z0-9]+', q.lower()) if w not in STOP and (len(w) > 2 or w.isdigit())}


def relevance(q, hit):
    t = terms(q)
    if not t:
        return 1.0
    n = len(t & set(re.findall(r'[a-z0-9]+', (hit['title'] + ' ' + hit['excerpt']).lower())))
    return n / len(t) if n >= min(2, len(t)) else 0.0  # one shared word (e.g. 'large') is not relevance


class _Text(HTMLParser):
    SKIP = {'script', 'style', 'nav', 'header', 'footer', 'noscript', 'svg', 'form', 'aside'}

    def __init__(self):
        super().__init__()
        self.depth, self.parts = 0, []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP: self.depth += 1

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth: self.depth -= 1

    def handle_data(self, data):
        if not self.depth and data.strip(): self.parts.append(data.strip())


def page_text(markup):
    p = _Text()
    p.feed(markup)
    return re.sub(r'\s+', ' ', ' '.join(p.parts))


def best_window(text, q, size=EXCERPT):
    """The ~size-char run of sentences that matches the query terms best (ties: earliest)."""
    t = terms(q)
    sents = [s for s in re.split(r'(?<=[.!?])\s+', text) if s]
    if not t or len(text) <= size:
        return text[:size]
    best, best_score = (0, 0), -1
    for i in range(len(sents)):
        j, n = i, 0
        while j < len(sents) and n < size:
            n += len(sents[j]) + 1; j += 1
        score = len(t & set(re.findall(r'[a-z0-9]+', ' '.join(sents[i:j]).lower())))
        if score > best_score: best, best_score = (i, j), score
    i, j = best
    while i < j - 1 and not t & set(re.findall(r'[a-z0-9]+', sents[i].lower())):
        i += 1  # start at the first matching sentence so the cut-off never drops it
    return ' '.join(sents[i:j])[:size]


def _clean(s):
    return re.sub(r'\s+', ' ', unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()


REGISTRY, DEFAULTS = {}, set()
PLUGIN_DIR = Path(__file__).resolve().parent / 'research_methods'


def method(name, default=True):
    def deco(fn):
        REGISTRY[name] = fn
        DEFAULTS.discard(name)
        if default: DEFAULTS.add(name)
        return fn
    return deco


def load_plugins(directory=PLUGIN_DIR):
    for f in sorted(Path(directory).glob('*.py')) if Path(directory).is_dir() else []:
        spec = importlib.util.spec_from_file_location('research_method_' + f.stem, f)
        spec.loader.exec_module(importlib.util.module_from_spec(spec))


def _article(url, snippet, q):
    """Query-relevant window of raw page text (safe URLs only); the feed snippet if the fetch fails or is boilerplate."""
    if _safe_url(url):
        try:
            text = page_text(_get(url, timeout=8))
            if len(text) >= 200 and not BOILERPLATE.search(text[:800]):
                return best_window(text, q), 'page-text'
        except Exception:
            pass  # keep the snippet; the hit is still logged
    return snippet, 'snippet'


def _upgrade(hits, q, top):
    """Replace snippets of the first `top` hits with article text, fetched in parallel."""
    with ThreadPoolExecutor(max_workers=4) as pool:
        for h, (text, kind) in zip(hits[:top], pool.map(lambda h: _article(h['url'], h['excerpt'], q), hits[:top])):
            h['excerpt'], h['kind'] = text, kind
    return hits


def _rss_date(s):
    try:
        return parsedate_to_datetime(s).date().isoformat()
    except (TypeError, ValueError):
        return ''


def _no_dtd(xml):
    if '<!DOCTYPE' in xml or '<!ENTITY' in xml:  # stdlib XML: refuse entity tricks
        raise ValueError('unexpected DTD')
    return xml


# ---- scholarly ---------------------------------------------------------------------------------
@method('openalex')
def openalex(q):
    data = json.loads(_get('https://api.openalex.org/works?per-page=5&filter=has_abstract:true&select=title,doi,id,publication_year,abstract_inverted_index&search=' + urllib.parse.quote(q)))
    out = []
    for w in data.get('results', []):
        inv = w.get('abstract_inverted_index') or {}
        words = sorted((i, t) for t, idx in inv.items() for i in idx)
        out.append(dict(source='openalex', title=w.get('title') or '', url=w.get('doi') or w.get('id') or '',
                        date=str(w.get('publication_year') or ''), excerpt=' '.join(t for _, t in words), kind='abstract'))
    return out


@method('crossref')
def crossref(q):
    data = json.loads(_get('https://api.crossref.org/works?rows=5&filter=has-abstract:true&select=title,URL,issued,abstract&query=' + urllib.parse.quote(q)))
    return [dict(source='crossref', title=(w.get('title') or [''])[0], url=w.get('URL', ''),
                 date=str((((w.get('issued') or {}).get('date-parts') or [[None]])[0] or [None])[0] or ''),
                 excerpt=_clean(w.get('abstract')), kind='abstract') for w in data.get('message', {}).get('items', [])]


@method('arxiv')
def arxiv(q):
    root = ET.fromstring(_no_dtd(_get('https://export.arxiv.org/api/query?max_results=4&search_query=all:' + urllib.parse.quote_plus(q))))
    ns = '{http://www.w3.org/2005/Atom}'
    return [dict(source='arxiv', title=_clean(e.findtext(ns + 'title')), url=(e.findtext(ns + 'id') or '').strip(),
                 date=(e.findtext(ns + 'published') or '')[:10], excerpt=_clean(e.findtext(ns + 'summary')), kind='abstract')
            for e in root.findall(ns + 'entry')]


@method('europepmc')
def europepmc(q):
    data = json.loads(_get('https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&pageSize=4&query=' + urllib.parse.quote(q)))
    return [dict(source='europepmc', title=_clean(r.get('title')), date=str(r.get('pubYear') or ''), kind='abstract',
                 url=('https://doi.org/' + r['doi']) if r.get('doi') else f"https://europepmc.org/article/{r.get('source')}/{r.get('id')}",
                 excerpt=_clean(r.get('abstractText'))) for r in data.get('resultList', {}).get('result', [])]


@method('semanticscholar', default=False)  # keyless tier answers 429 almost always; opt in to retry
def semanticscholar(q):
    data = json.loads(_get('https://api.semanticscholar.org/graph/v1/paper/search?limit=4&fields=title,abstract,year,url&query=' + urllib.parse.quote(q)))
    return [dict(source='semanticscholar', title=p.get('title') or '', url=p.get('url') or '', date=str(p.get('year') or ''),
                 excerpt=_clean(p.get('abstract')), kind='abstract') for p in data.get('data', [])]


# ---- reference ---------------------------------------------------------------------------------
def _wiki(domain, source, q):
    data = json.loads(_get(f'https://{domain}/w/api.php?action=query&format=json&generator=search&gsrlimit=3&prop=extracts&exintro=1&explaintext=1&exlimit=3&gsrsearch=' + urllib.parse.quote(q)))
    return [dict(source=source, title=pg.get('title', ''), url=f"https://{domain}/?curid={pg.get('pageid')}", date='',
                 excerpt=_clean(pg.get('extract'))[:EXCERPT], kind='extract') for pg in data.get('query', {}).get('pages', {}).values()]


@method('wikipedia')
def wikipedia(q):
    return _wiki('en.wikipedia.org', 'wikipedia', q)


@method('wikinews')
def wikinews(q):
    return _wiki('en.wikinews.org', 'wikinews', q)


# ---- live news ---------------------------------------------------------------------------------
def _bing_rss(url, q, fetch_top):
    """Parse a Bing RSS feed (news or web). Publisher URL is unwrapped from the click-tracker."""
    out = []
    for item in ET.fromstring(_no_dtd(_get(url))).findall('.//item')[:8]:
        link = item.findtext('link') or ''
        out.append(dict(title=_clean(item.findtext('title')), url=urllib.parse.parse_qs(urllib.parse.urlparse(link).query).get('url', [link])[0],
                        date=_rss_date(item.findtext('pubDate')), excerpt=_clean(item.findtext('description')), kind='snippet'))
    return _upgrade(out, q, fetch_top)


def _tag(hits, source):
    return [dict(h, source=source) for h in hits]


def _enc(s):
    return urllib.parse.quote(s)


@method('bing_news')
def bing_news(q):
    """Live news via Bing News RSS (keyless, ~0.3 s)."""
    return _tag(_bing_rss('https://www.bing.com/news/search?format=rss&q=' + _enc(q), q, 2), 'bing_news')


MARKETS = ('en-US', 'en-GB', 'en-IN', 'en-AU', 'en-CA', 'en-IE', 'en-ZA', 'en-SG')


def _safe(fn, *a):
    try:
        return fn(*a)
    except Exception:
        return []  # one regional edition failing must not hide the others


@method('global_news')
def global_news(q):
    """Same live-news index across regional editions (parallel, deduped): non-U.S. coverage and breadth."""
    with ThreadPoolExecutor(max_workers=len(MARKETS)) as pool:
        groups = list(pool.map(lambda m: _safe(_bing_rss, f'https://www.bing.com/news/search?format=rss&setmkt={m}&q=' + _enc(q), q, 0), MARKETS))
    seen, out = set(), []
    for g in groups:
        for h in g:
            if _canon(h['url']) not in seen: seen.add(_canon(h['url'])); out.append(h)
    return _tag(_upgrade(out[:6], q, 6), 'global_news')


LEGAL_OUTLETS = ('law.com', 'reuters.com', 'bloomberglaw.com', 'abajournal.com', 'abovethelaw.com', 'law360.com', 'artificiallawyer.com',
                 'legaldive.com', 'lawsites.com', 'americanlawyer.com', 'thelawyer.com', 'jdsupra.com', 'natlawreview.com')


def _sites(sites):
    return '(' + ' OR '.join('site:' + s for s in sites) + ')'


@method('legal_news')
def legal_news(q):
    """Live news restricted to curated legal-industry outlets (accuracy for law-practice questions)."""
    return _tag(_bing_rss('https://www.bing.com/news/search?format=rss&q=' + _enc(q + ' ' + _sites(LEGAL_OUTLETS)), q, 3), 'legal_news')


@method('hackernews')
def hackernews(q):
    """Tech-community links and discussion (Algolia, keyless); words are optional so long queries still match."""
    data = json.loads(_get('https://hn.algolia.com/api/v1/search?tags=story&hitsPerPage=4&optionalWords=' + _enc(q) + '&query=' + _enc(q)))
    hits = [dict(source='hackernews', title=h.get('title') or '', url=h.get('url') or f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                 date=(h.get('created_at') or '')[:10], excerpt=_clean(h.get('story_text')), kind='snippet') for h in data.get('hits', [])]
    return _upgrade(hits, q, 2)


_gdelt_lock, _gdelt_last = threading.Lock(), [0.0]


@method('gdelt', default=False)  # accurate but ~5.5 s per query; opt in with --research-methods
def gdelt(q):
    """Global news index (keyless; asks for one request per ~5 s, so calls are serialized)."""
    words = ' '.join(w for w in re.findall(r'[A-Za-z0-9]+', q) if len(w) > 2)  # GDELT rejects short keywords
    with _gdelt_lock:
        time.sleep(max(0.0, _gdelt_last[0] + 5.5 - time.monotonic()))
        try:
            data = _get('https://api.gdeltproject.org/api/v2/doc/doc?mode=artlist&format=json&maxrecords=4&sort=datedesc&query=' + _enc(words))
        finally:
            _gdelt_last[0] = time.monotonic()
    hits = [dict(source='gdelt', title=a.get('title', ''), url=a.get('url', ''), date=(a.get('seendate') or '')[:8], excerpt='', kind='snippet')
            for a in json.loads(data).get('articles', [])]
    return _upgrade(hits, q, 3)


# ---- official / general web --------------------------------------------------------------------
@method('federal_register')
def federal_register(q):
    """U.S. rules, notices and proposals (keyless official API); abstracts are agency text."""
    data = json.loads(_get('https://www.federalregister.gov/api/v1/documents.json?per_page=5&order=relevance&conditions[term]=' + _enc(q)))
    return [dict(source='federal_register', title=d.get('title', ''), url=d.get('html_url', ''), date=d.get('publication_date', ''),
                 excerpt=_clean(d.get('abstract')), kind='abstract') for d in data.get('results', [])]


@method('bing_web')
def bing_web(q):
    """General web search via Bing's RSS endpoint (keyless, ~0.2 s)."""
    return _tag(_bing_rss('https://www.bing.com/search?format=rss&count=8&q=' + _enc(q), q, 3), 'bing_web')


@method('gov_web')
def gov_web(q):
    """U.S. government sites (.gov): courts, agencies, statistics (BLS, Census), Congress."""
    return _tag(_bing_rss('https://www.bing.com/search?format=rss&count=8&q=' + _enc(q + ' site:gov'), q, 3), 'gov_web')


ORG_SITES = ('brookings.edu', 'rand.org', 'nber.org', 'ssrn.com', 'americanbar.org', 'nalp.org', 'pewresearch.org', 'mckinsey.com',
             'weforum.org', 'oecd.org', 'law.stanford.edu', 'law.harvard.edu', 'clp.law.harvard.edu', 'thomsonreuters.com')


@method('research_orgs')
def research_orgs(q):
    """Think tanks, bar bodies, consultancies and law-school centers (curated site scope)."""
    return _tag(_bing_rss('https://www.bing.com/search?format=rss&count=8&q=' + _enc(q + ' ' + _sites(ORG_SITES)), q, 3), 'research_orgs')


@method('web', default=False)  # blocked by bot challenges as of 2026-11; select explicitly to retry
def ddg(q):
    html = _get('https://html.duckduckgo.com/html/', urllib.parse.urlencode({'q': q}).encode())
    links = re.findall(r'class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', html, re.S)
    snippets = re.findall(r'class="result__snippet"[^>]*>(.*?)</a>', html, re.S)
    if not links:
        raise RuntimeError('no results parsed (likely bot challenge)')
    out = []
    for i, (href, title) in enumerate(links[:5]):
        if href.startswith('//'): href = 'https:' + href
        url = urllib.parse.parse_qs(urllib.parse.urlparse(href).query).get('uddg', [href])[0]
        out.append(dict(source='web', title=_clean(title), url=url, date='', excerpt=_clean(snippets[i]) if i < len(snippets) else '', kind='snippet'))
    return _upgrade(out, q, 2)


# ---- orchestration -----------------------------------------------------------------------------
def _query(item):
    actor, q, fns = item
    hits, errors = [], []

    def call(fn):
        try:
            return fn, fn(q), None
        except Exception as exc:
            return fn, [], type(exc).__name__

    with ThreadPoolExecutor(max_workers=len(fns)) as pool:  # every method for a query runs at once
        for fn, got, err in pool.map(call, fns):
            hits += [dict(dict(date='', kind='snippet'), **h, actor=actor, query=q) for h in got]  # plugin hits may omit date/kind
            if err: errors.append(dict(backend=getattr(fn, '__name__', '?'), error=err))
    return actor, q, hits, errors


def run(requests, *, methods=None, workers=4):
    """requests: [(actor, query)]. Returns (packet_text, log). Raises if nothing was admitted."""
    load_plugins()
    names = list(methods or [n for n in REGISTRY if n in DEFAULTS])
    unknown = [n for n in names if n not in REGISTRY]
    if unknown:
        raise ValueError(f'unknown research method(s) {unknown}; available {sorted(REGISTRY)}')
    fns = [REGISTRY[n] for n in names]
    seen_q, uniq = set(), []
    for a, q in requests:
        if q not in seen_q: seen_q.add(q); uniq.append((a, q, fns))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(_query, uniq))
    admitted, seen, excluded, log = [], set(), [], []
    for actor, q, hits, errors in results:
        kept, by = 0, {}
        for h in hits:
            h['score'] = round(relevance(q, h), 2)
            by.setdefault(h['source'], []).append(h)
        for grp in by.values():
            grp.sort(key=lambda h: -h['score'])
        for h in (x for grp in zip_longest(*by.values()) for x in grp if x):  # round-robin across methods
            keys = {_canon(h['url']), _title_key(h['title'])} - {''}
            if not h['excerpt'].strip() or not h['title'].strip():
                reason = 'no excerpt or title'
            elif h['score'] < MIN_RELEVANCE:
                reason = 'low relevance'
            elif keys & seen:
                reason = 'duplicate'
            elif kept >= PER_QUERY or len(admitted) >= MAX_ITEMS:
                reason = 'cap'
            else:
                seen |= keys; kept += 1; admitted.append(h); continue
            excluded.append(dict(query=q, source=h['source'], url=h['url'], reason=reason, score=h['score']))
        log.append(dict(actor=actor, query=q, hits=len(hits), admitted=kept, errors=errors))
    if not admitted:
        raise RuntimeError('Research returned no admissible excerpts (network blocked, all methods failed or nothing relevant); stopping, no fallback')
    today = time.strftime('%Y-%m-%d')
    lines = [f'Common research packet v0.2. Raw search excerpts retrieved by the coordinator on {today}, identical for every participant. '
             'Unverified, not full text, not human-dispositioned; a missing result means not found. Kind: abstract = scholarly abstract; '
             'page-text = best-matching passage of the article; snippet = search-feed summary.']
    for i, h in enumerate(admitted, 1):
        h['id'] = f'R{i:02}'
        lines.append(f'\n[{h["id"]}] {h["title"]} | {h["source"]} ({h["kind"]}) | {h["date"] or "undated"} | {h["url"]}\n(requested by {h["actor"]})\n{h["excerpt"][:EXCERPT]}')
    return '\n'.join(lines), dict(retrieved=today, methods=names, min_relevance=MIN_RELEVANCE, queries=log, excluded=excluded,
                                  admitted=[{k: h[k] for k in ('id', 'source', 'kind', 'title', 'url', 'date', 'score', 'actor', 'query')} for h in admitted])

"""Authenticated loopback research desk; trusted coordinator, not worker isolation.

python -m scripts.chamber_web --open
Real runs use the supervised, explicitly NON-SECURE native subscription route.
No automatic research, qualification, publication, role switching or fake data.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import hmac
import json
import mimetypes
import re
import secrets
import threading
from datetime import datetime, timedelta
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

from scripts.chamber_live import _atomic_status, _packet, run_live
from scripts.agent_contract import load_json
from scripts.agent_supervisor import _read_journal
from scripts.chamber_live_provider import LIMITATION, ROUTE, QualifiedProvider
from scripts.run_library import load_run
from scripts.run_library_web import build
from scripts.runtime_ownership import acquire_lifecycle

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / 'scripts/chamber_web_assets'
ID = re.compile(r'live-[a-f0-9]{32}\Z')
REQUEST_ID = re.compile(r'[a-zA-Z0-9_-]{8,80}\Z')


def read_json(path):
    safe_file(Path(path))
    return json.loads(Path(path).read_text(encoding='utf-8'))


def safe_file(path):
    for part in (path, *path.parents):
        info = part.lstat()
        if part.is_symlink() or getattr(info, 'st_file_attributes', 0) & 0x400:
            raise ValueError('Linked runtime files are not permitted')


class ResearchDesk:
    def __init__(self, directory, *, provider=None, runner=run_live, load_archive=True):
        self.path = Path(directory).resolve()
        self.path.mkdir(parents=True, exist_ok=True)
        safe_file(Path(directory).absolute())
        self.owner = acquire_lifecycle(self.path / 'web-owner')
        self.lock = threading.RLock()
        self.provider = provider or QualifiedProvider()
        self.runner = runner
        self.active = None
        self.jobs = {}
        self.archive = None
        self.library = {}
        try:
            (self.path / 'jobs').mkdir(exist_ok=True)
            safe_file(self.path / 'jobs')
            for path in (self.path / 'jobs').glob('live-*.json'):
                job = read_json(path)
                if (not isinstance(job, dict) or set(job) - {'id', 'request_id', 'payload', 'resume_ids', 'error'}
                        or not isinstance(job.get('id'), str) or not ID.fullmatch(job['id']) or path.stem != job['id']
                        or not isinstance(job.get('request_id'), str) or not REQUEST_ID.fullmatch(job['request_id'])
                        or not isinstance(job.get('resume_ids'), list)
                        or any(not isinstance(i, str) or not REQUEST_ID.fullmatch(i) for i in job['resume_ids'])
                        or not isinstance(job.get('payload'), dict)
                        or set(job['payload']) != {'question', 'sources', 'non_secure'}
                        or job['payload']['non_secure'] is not True):
                    raise ValueError('Invalid persisted job identity')
                _packet(job['payload']['question'], job['payload']['sources'])
                if any(existing['request_id'] == job['request_id'] for existing in self.jobs.values()):
                    raise ValueError('Duplicate persisted request ID')
                self.jobs[job['id']] = job
            if load_archive:
                self.archive = load_run()
                output = self.path / ('reader-' + secrets.token_hex(8))
                build(self.archive, output)
                self.library = {'/library/' + p.relative_to(output).as_posix(): p
                                for p in output.rglob('*') if p.is_file() and not p.is_symlink()}
        except BaseException:
            self.owner.close()
            raise

    def close(self):
        self.owner.close()

    def _run_path(self, ident):
        if not isinstance(ident, str) or not ID.fullmatch(ident) or ident not in self.jobs:
            raise KeyError('Unknown run')
        runs = self.path / 'runs'
        if runs.exists():
            safe_file(runs)
        output = runs / ident
        if output.exists():
            safe_file(output)
        return output

    def _save_job(self, job):
        _atomic_status(self.path / 'jobs' / (job['id'] + '.json'), job)
        self.jobs[job['id']] = job

    def _work(self, ident):
        with self.lock:
            job = copy.deepcopy(self.jobs[ident])
        output = self._run_path(ident)
        resume = (output / 'live-run.json').is_file()
        try:
            kwargs = {'provider_factory': self.provider.factory, 'route_admission': self.provider.admit,
                      'non_secure': True, 'resume': resume}
            if not resume:
                kwargs.update(question=job['payload']['question'], sources=job['payload']['sources'], route=ROUTE)
            self.runner(output, **kwargs)
        except Exception as error:
            with self.lock:
                job = copy.deepcopy(self.jobs[ident])
                job['error'] = type(error).__name__ + ': run stopped; inspect saved attempts before recovery.'
                from scripts.chamber_gateway import gateway_failure
                diagnostic = gateway_failure(error)
                if diagnostic:
                    job['error'] = diagnostic['code'] + ': ' + diagnostic['action']
                self._save_job(job)
        finally:
            with self.lock:
                self.active = None

    def _start(self, ident):
        if self.active is not None:
            raise RuntimeError('Another hearing is running. Wait for it to finish before starting another.')
        self.active = ident
        threading.Thread(target=self._work, args=(ident,), daemon=True, name='chamber-run').start()

    def create(self, payload):
        if not isinstance(payload, dict) or set(payload) != {'question', 'sources', 'acknowledge_non_secure', 'request_id'}:
            raise ValueError('Question, sources, request ID and explicit NON-SECURE choice required')
        if payload['acknowledge_non_secure'] is not True:
            raise ValueError('Explicit NON-SECURE research authorization required')
        request_id = payload['request_id']
        if not isinstance(request_id, str) or not REQUEST_ID.fullmatch(request_id):
            raise ValueError('Invalid request ID')
        sources = payload['sources']
        if not isinstance(sources, list) or not all(isinstance(s, dict) and set(s) == {'title', 'url', 'read_scope', 'text'} for s in sources):
            raise ValueError('Each source needs title, URL/locator, read scope and captured text')
        normalized = {'question': payload['question'], 'sources': [
            {'id': f'S{index}', 'title': s['title'], 'locator': s['url'], 'text': s['text'], 'read_scope': s['read_scope']}
            for index, s in enumerate(sources, 1)], 'non_secure': True}
        _packet(normalized['question'], normalized['sources'])
        with self.lock:
            for job in self.jobs.values():
                if job['request_id'] == request_id:
                    if job['payload'] != normalized:
                        raise RuntimeError('Request ID already belongs to different frozen inputs')
                    return {'id': job['id']}
            self.provider.admit(ROUTE)
            if self.active is not None:
                raise RuntimeError('Another hearing is running. Wait for it to finish.')
            ident = 'live-' + secrets.token_hex(16)
            self._save_job({'id': ident, 'request_id': request_id, 'payload': normalized, 'resume_ids': []})
            self._start(ident)
            return {'id': ident}

    def detail(self, ident):
        with self.lock:
            output = self._run_path(ident)
            job = self.jobs[ident]
            status = read_json(output / 'status.json') if (output / 'status.json').is_file() else {'state': 'queued', 'phase': 'preparation', 'completed_stages': 0, 'attempts': []}
            running = self.active == ident
            if status['state'] in ('running', 'queued') and not running:
                status['state'] = 'interrupted'
            result = read_json(output / 'result.json') if (output / 'result.json').is_file() else None
            events = []
            if status['state'] == 'complete' and result and (output / 'export.json').is_file():
                events = read_json(output / 'export.json')['events']
            unsafe = any(a['state'] in ('unknown', 'dispatched', 'failed') for a in status.get('attempts', []))
            journal = output / 'supervisor/attempts.jsonl'
            if not running and journal.is_file():
                safe_file(journal)
                unsafe = unsafe or any(row['state'] in ('unknown', 'dispatched', 'failed') for row in _read_journal(journal).values())
            return {**status, 'id': ident, 'question': job['payload']['question'],
                    'sources': [{**s, 'url': s['locator']} for s in job['payload']['sources']],
                    'events': events, 'result': result, 'tally': result.get('tally') if result else None,
                    'error': job.get('error', status.get('error')),
                    'content_audit': self._content_audit(ident, output),
                    'can_resume': not running and status['state'] != 'complete' and not unsafe}

    def _content_audit(self, ident, output):
        """Optional coordinator rejection, bound to exact export bytes; never approval."""
        directory = self.path / 'audits'
        audit = directory / (ident + '.json')
        try:
            try:
                directory.lstat()
            except FileNotFoundError:
                return None
            safe_file(directory)
            try:
                info = audit.lstat()
            except FileNotFoundError:
                return None
            safe_file(audit)
            if info.st_size > 16384:
                raise ValueError('Audit record too large')
            record = load_json(audit.read_text(encoding='utf-8'))
            fields = {'schema_version', 'run_id', 'export_sha256', 'status', 'reason',
                      'recorded_at_utc', 'recorded_by'}
            if (not isinstance(record, dict) or set(record) != fields
                    or type(record['schema_version']) is not int or record['schema_version'] != 1
                    or record['run_id'] != ident or record['status'] != 'content-rejected'
                    or record['recorded_by'] != 'coordinator'
                    or not isinstance(record['reason'], str) or not record['reason'].strip()
                    or len(record['reason']) > 2000
                    or not isinstance(record['export_sha256'], str)
                    or not re.fullmatch(r'[0-9a-f]{64}', record['export_sha256'])
                    or not isinstance(record['recorded_at_utc'], str)):
                raise ValueError('Invalid content audit')
            recorded = datetime.fromisoformat(record['recorded_at_utc'].replace('Z', '+00:00'))
            if recorded.utcoffset() != timedelta(0):
                raise ValueError('Audit time must be UTC')
            export = output / 'export.json'
            safe_file(export)
            if hashlib.sha256(export.read_bytes()).hexdigest() != record['export_sha256']:
                raise ValueError('Audit export hash differs')
            return record
        except (OSError, ValueError, TypeError, RecursionError):
            return {'status': 'unverified-audit', 'reason':
                    'A saved coordinator warning could not be verified against this export. '
                    'Do not treat this run as accepted output.'}

    def resume(self, ident, payload):
        if not isinstance(payload, dict) or set(payload) != {'request_id'} or not isinstance(payload['request_id'], str) or not REQUEST_ID.fullmatch(payload['request_id']):
            raise ValueError('Explicit recovery request ID required')
        with self.lock:
            self._run_path(ident)
            job = copy.deepcopy(self.jobs[ident])
            if payload['request_id'] in job['resume_ids']:
                return {'id': ident}
            if not self.detail(ident)['can_resume']:
                raise RuntimeError('Run cannot resume automatically; preserve and inspect unknown or rejected attempts')
            self.provider.admit(ROUTE)
            if self.active:
                raise RuntimeError('Another hearing is running')
            job['resume_ids'].append(payload['request_id'])
            job.pop('error', None)
            self._save_job(job)
            self._start(ident)
            return {'id': ident}

    def state(self):
        with self.lock:
            runs = [{k: v for k, v in self.detail(ident).items() if k not in ('sources', 'events', 'attempts', 'result', 'tally')}
                    for ident in self.jobs]
        return {'provider': self.provider.status(), 'mode': 'non-secure-research', 'limitations': LIMITATION,
                'archives': [{'id': self.archive['run_id'], 'title': self.archive['status']['question'],
                              'url': '/library/index.html'}] if self.archive else [], 'runs': runs}

    def historical_packet(self):
        if self.archive is None:
            raise KeyError('Archive unavailable')
        return {'question': self.archive['status']['question'], 'sources': [
            {'id': ident, 'title': item['metadata']['title'], 'url': item['metadata']['url'],
             'read_scope': 'Historical captured excerpt; not refreshed', 'text': item['text']}
            for ident, item in self.archive['research'].items()]}


def make_server(directory, port=0, **desk_options):
    desk = ResearchDesk(directory, **desk_options)
    launch_token = secrets.token_urlsafe(32)
    session_token = secrets.token_urlsafe(32)

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass  # Never log source text, session capabilities or model outputs.

        def reply(self, status, value, mime='application/json; charset=utf-8', headers=None):
            body = json.dumps(value, ensure_ascii=False).encode() if mime.startswith('application/json') else value
            try:
                self.send_response(status)
                self.send_header('Content-Type', mime)
                self.send_header('Content-Length', str(len(body)))
                self.send_header('Cache-Control', 'no-store')
                self.send_header('Referrer-Policy', 'no-referrer')
                self.send_header('X-Content-Type-Options', 'nosniff')
                self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
                for key, val in (headers or {}).items():
                    self.send_header(key, val)
                self.end_headers()
                self.wfile.write(body)
            except ConnectionError:
                self.close_connection = True  # Peer left; do not write a second error response.

        def host_ok(self):
            return self.headers.get('Host') == f'127.0.0.1:{self.server.server_port}'

        def authenticated(self):
            cookie = SimpleCookie()
            try:
                cookie.load(self.headers.get('Cookie', ''))
                value = cookie['chamber_session'].value
                return hmac.compare_digest(value, session_token)
            except (KeyError, ValueError, TypeError):
                return False

        def do_GET(self):
            if not self.host_ok():
                return self.reply(403, {'error': 'Loopback host required'})
            path = urlsplit(self.path).path
            if hmac.compare_digest(path, '/launch/' + launch_token):
                return self.reply(303, b'', 'text/plain', {'Set-Cookie': f'chamber_session={session_token}; HttpOnly; SameSite=Strict; Path=/', 'Location': '/'})
            public = {'/': 'index.html', '/app.js': 'app.js', '/style.css': 'style.css'}
            if path in public:
                file = WEB / public[path]
                return self.reply(200, file.read_bytes(), mimetypes.guess_type(file.name)[0] + '; charset=utf-8')
            if not self.authenticated():
                return self.reply(401, {'error': 'Open the local launcher to sign in'})
            try:
                if path == '/api/state':
                    return self.reply(200, desk.state())
                if path == '/api/historical-packet':
                    return self.reply(200, desk.historical_packet())
                if path.startswith('/api/runs/'):
                    return self.reply(200, desk.detail(path[len('/api/runs/'):]))
                decoded = unquote(path)
                if decoded in desk.library:
                    file = desk.library[decoded]
                    safe_file(file)
                    return self.reply(200, file.read_bytes(), mimetypes.guess_type(file.name)[0] or 'application/octet-stream')
                return self.reply(404, {'error': 'Record unavailable'})
            except KeyError:
                return self.reply(404, {'error': 'Record unavailable'})
            except (ValueError, OSError, RuntimeError):
                return self.reply(503, {'error': 'Saved record unavailable; original files preserved'})

        def do_POST(self):
            expected = f'http://127.0.0.1:{self.server.server_port}'
            if not self.host_ok() or self.headers.get('Origin') != expected or self.headers.get('X-Chamber-Request') != '1':
                return self.reply(403, {'error': 'Same-origin local action required'})
            if not self.authenticated():
                return self.reply(401, {'error': 'Open the local launcher to sign in'})
            if self.headers.get('Content-Type', '').split(';')[0] != 'application/json':
                return self.reply(415, {'error': 'JSON required'})
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= 100000:
                    raise ValueError('Request exceeds 100000 byte limit')
                self.connection.settimeout(10)
                payload = json.loads(self.rfile.read(length))
                path = urlsplit(self.path).path
                if path == '/api/runs':
                    return self.reply(202, desk.create(payload))
                match = re.fullmatch(r'/api/runs/(live-[a-f0-9]{32})/resume', path)
                if match:
                    return self.reply(202, desk.resume(match[1], payload))
                return self.reply(404, {'error': 'Action unavailable'})
            except (ValueError, TypeError, UnicodeError) as error:
                return self.reply(400, {'error': str(error) if isinstance(error, ValueError) else 'Invalid request'})
            except KeyError:
                return self.reply(404, {'error': 'Run unavailable'})
            except RuntimeError as error:
                return self.reply(409, {'error': str(error)})
            except OSError:
                return self.reply(503, {'error': 'Storage unavailable; retry the same request ID'})

    try:
        server = ThreadingHTTPServer(('127.0.0.1', port), Handler)
    except BaseException:
        desk.close()
        raise
    server.desk = desk
    server.launch_url = f'http://127.0.0.1:{server.server_port}/launch/{launch_token}'
    return server


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=0)
    parser.add_argument('--data-dir', type=Path, default=ROOT / '.chamber-runtime/research-desk')
    parser.add_argument('--open', action='store_true')
    args = parser.parse_args()
    try:
        server = make_server(args.data_dir, args.port)
    except OSError:
        # Reopening the launcher should open its already-running desk.
        import urllib.request
        launch_file = args.data_dir / 'launch.json'
        if not args.open or not launch_file.is_file():
            raise
        prior = read_json(launch_file)
        address = urlsplit(prior.get('url', ''))
        if address.scheme != 'http' or address.hostname != '127.0.0.1' or not address.port or not re.fullmatch(r'/launch/[A-Za-z0-9_-]+', address.path):
            raise ValueError('Invalid saved local launch address')
        with urllib.request.urlopen(f'http://127.0.0.1:{address.port}/', timeout=3) as response:
            if b'AI Outcomes' not in response.read(16384):
                raise RuntimeError('Saved port is not a research desk')
        import webbrowser
        webbrowser.open(prior['url'])
        print(f'Opened existing research desk on port {address.port}', flush=True)
        return
    # This local file is a bearer capability. It is ignored and never published.
    _atomic_status(args.data_dir / 'launch.json', {'url': server.launch_url, 'port': server.server_port})
    print(f'Research desk: http://127.0.0.1:{server.server_port} (open using launcher)', flush=True)
    if args.open:
        import webbrowser
        webbrowser.open(server.launch_url)
    try:
        server.serve_forever()
    finally:
        server.server_close()
        server.desk.close()


if __name__ == '__main__':
    main()

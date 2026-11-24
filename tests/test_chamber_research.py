"""Public research transport boundary tests; no DNS or network calls."""
import io
import socket
import ssl
import unittest
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError

from scripts import chamber_research as research


PUBLIC = [(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, '', ('93.184.216.34', 80))]


def response_socket(status='200 OK', headers='', body=b'public text'):
    sock = MagicMock()
    raw = f'HTTP/1.1 {status}\r\nContent-Length: {len(body)}\r\n{headers}\r\n'.encode() + body
    sock.makefile.return_value = io.BytesIO(raw)
    return sock


class ResearchBoundaryTests(unittest.TestCase):
    def test_local_aliases_and_malformed_urls_are_not_fetchable(self):
        for url in ('http://localhost./secret', 'http://[::ffff:127.0.0.1]/secret',
                    'http://0x7f000001/secret', 'http://2130706433/', 'http://127.1/',
                    'http://0177.0.0.1/', 'http://x.localhost/', 'http://x.local/',
                    'http://user:password@public.example/', 'http://@public.example/', 'http://public.example:99999/',
                    'http://[broken/', 'http://public.example/\r\nX: x', 'file:///tmp/x'):
            with self.subTest(url=url):
                self.assertFalse(research._safe_url(url))
                with patch.object(socket, 'getaddrinfo') as dns, patch.object(socket, 'socket') as connect:
                    with self.assertRaises(ValueError):
                        research._get(url)
                    dns.assert_not_called()
                    connect.assert_not_called()
        self.assertTrue(research._safe_url('https://example.com/a'))

    def test_private_or_mixed_dns_answers_refuse_before_connection(self):
        for address in ('127.0.0.1', '10.0.0.1', '169.254.169.254', '::1',
                        'fc00::1', '224.0.0.1', '::ffff:127.0.0.1'):
            bad = (socket.AF_INET6 if ':' in address else socket.AF_INET,
                   socket.SOCK_STREAM, socket.IPPROTO_TCP, '', (address, 80))
            for answers in ([bad], PUBLIC + [bad]):
                with self.subTest(address=address), patch.object(socket, 'getaddrinfo', return_value=answers), \
                        patch.object(socket, 'socket') as connect:
                    with self.assertRaises(ValueError):
                        research._get('http://public.example/')
                    connect.assert_not_called()

    def test_public_fetch_pins_socket_address_and_preserves_host(self):
        sock = response_socket()
        with patch.object(socket, 'getaddrinfo', return_value=PUBLIC) as dns, \
                patch.object(socket, 'socket', return_value=sock):
            self.assertEqual(research._get('http://public.example/article?q=x'), 'public text')
        dns.assert_called_once()
        sock.connect.assert_called_once_with(('93.184.216.34', 80))
        sent = b''.join(call.args[0] for call in sock.sendall.call_args_list)
        self.assertIn(b'Host: public.example\r\n', sent)
        self.assertIn(b'GET /article?q=x HTTP/1.1', sent)
        sock.close.assert_called()

    def test_https_keeps_original_hostname_for_tls(self):
        sock = response_socket()
        context = ssl.create_default_context()
        addresses = [(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, '', ('93.184.216.34', 443))]
        with patch.object(socket, 'getaddrinfo', return_value=addresses), \
                patch.object(socket, 'socket', return_value=sock), \
                patch('ssl._create_default_https_context', return_value=context), \
                patch.object(context, 'wrap_socket', return_value=sock) as tls:
            self.assertEqual(research._get('https://public.example/'), 'public text')
        self.assertEqual(tls.call_args.kwargs['server_hostname'], 'public.example')

    def test_redirect_to_local_service_is_never_followed(self):
        sock = response_socket('302 Found', 'Location: http://127.0.0.1/secret\r\n')
        with patch.object(socket, 'getaddrinfo', return_value=PUBLIC) as dns, \
                patch.object(socket, 'socket', return_value=sock):
            with self.assertRaises(HTTPError) as raised:
                research._get('http://public.example/')
        self.assertEqual(raised.exception.code, 302)
        dns.assert_called_once()
        sock.connect.assert_called_once()

    def test_transient_retry_stays_bounded_and_rechecks_public_resolution(self):
        sockets = [response_socket('503 Unavailable'), response_socket()]
        with patch.object(socket, 'getaddrinfo', return_value=PUBLIC), \
                patch.object(socket, 'socket', side_effect=sockets), patch.object(research.time, 'sleep'):
            self.assertEqual(research._get('http://public.example/'), 'public text')
        self.assertTrue(all(sock.connect.call_args.args[0] == ('93.184.216.34', 80) for sock in sockets))

    def test_unavailable_ipv6_socket_falls_back_to_public_ipv4(self):
        ipv6 = (socket.AF_INET6, socket.SOCK_STREAM, socket.IPPROTO_TCP, '', ('2606:4700:4700::1111', 80, 0, 0))
        sock = response_socket()
        with patch.object(socket, 'getaddrinfo', return_value=[ipv6] + PUBLIC), \
                patch.object(socket, 'socket', side_effect=[OSError('IPv6 unavailable'), sock]) as create:
            self.assertEqual(research._get('http://public.example/'), 'public text')
        self.assertEqual(create.call_count, 2)
        sock.connect.assert_called_once_with(PUBLIC[0][4])

    def test_retry_rejects_dns_rebinding_before_second_connection(self):
        sock = response_socket('503 Unavailable')
        private = [(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, '', ('127.0.0.1', 80))]
        with patch.object(socket, 'getaddrinfo', side_effect=[PUBLIC, private]), \
                patch.object(socket, 'socket', return_value=sock) as create, patch.object(research.time, 'sleep'):
            with self.assertRaises(ValueError):
                research._get('http://public.example/')
        create.assert_called_once()

    def test_transient_failures_stop_after_three_attempts(self):
        sockets = [response_socket('503 Unavailable') for _ in range(3)]
        with patch.object(socket, 'getaddrinfo', return_value=PUBLIC) as dns, \
                patch.object(socket, 'socket', side_effect=sockets), patch.object(research.time, 'sleep') as sleep:
            with self.assertRaises(HTTPError):
                research._get('http://public.example/')
        self.assertEqual(dns.call_count, 3)
        self.assertEqual(sleep.call_count, 2)
        self.assertTrue(all(sock.close.called for sock in sockets))

    def test_tls_verification_failure_closes_without_retry(self):
        sock = response_socket()
        context = ssl.create_default_context()
        with patch.object(socket, 'getaddrinfo', return_value=PUBLIC) as dns, \
                patch.object(socket, 'socket', return_value=sock), \
                patch('ssl._create_default_https_context', return_value=context), \
                patch.object(context, 'wrap_socket', side_effect=ssl.SSLCertVerificationError('bad certificate')):
            with self.assertRaises(ssl.SSLCertVerificationError):
                research._get('https://public.example/')
        dns.assert_called_once()
        sock.close.assert_called()


if __name__ == '__main__':
    unittest.main()

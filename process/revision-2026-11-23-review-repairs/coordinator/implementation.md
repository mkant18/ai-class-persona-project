# Coordinator boundary repairs

Finding 6: reconstruct the complete proposed edition by sequential ledger patches. Each before span is nonempty and unambiguous at its application step; anchored insertions and deletions are supported. Existing protected passage and citation checks remain. Raw rejected output is retained without adding an edition. A dependent edit of newly introduced text is covered.

Finding 10: validate URL syntax, require every resolved address to be public, and connect directly to those validated socket addresses. Preserve Host and default TLS hostname/certificate verification. Refuse redirects, ambient proxies, IP literals and credentials. Retry only known transient HTTP statuses, at most three attempts, revalidating DNS each time. Plugins remain trusted coordinator code.

Baseline regressions failed in red-tests.log. Initial 18 focused tests passed. Independent review caught unavailable IPv6 socket construction preventing IPv4 fallback; construction now participates in fallback and cleanup. Added DNS rebinding during retry, three-attempt ceiling, and TLS verification failure regressions. Final 22 tests passed in critique-corrections-tests.log. Independent reviewer confirmed correction in independent-review.md. All transport tests use mocks; no public endpoint or provider was contacted.

GitBook read attempt: public process/records URL redirected to inaccessible app.gitbook.com administration URL; rendered synchronization remains unverified.

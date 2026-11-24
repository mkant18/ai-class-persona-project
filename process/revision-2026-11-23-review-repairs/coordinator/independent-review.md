# Independent review of coordinator repairs

Reviewed 2026-11-24 by the runtime worker, independently of the coordinator implementation. Scope: current changes to `scripts/support_agents.py`, `scripts/chamber_research.py`, `tests/test_support_agents.py`, and new `tests/test_chamber_research.py`. Production files were not edited by this reviewer. All probes were offline; no DNS, network, provider, or account qualification occurred.

## Finding requiring correction

**P2: Socket creation failure prevents fallback to another validated address.** In `scripts/chamber_research.py`, `_connect_public` constructs `socket.socket(...)` outside its `try`. If a public IPv6 address comes first but the host cannot create an IPv6 socket, an `OSError` exits the function even when a usable public IPv4 address follows. The former standard-library connection path tried subsequent addresses after socket construction errors. Move socket construction into the protected block, initialize the variable to `None`, and close it conditionally on failure. Add a regression with the first socket constructor raising and the second returning a usable socket.

Offline reproduction used two public DNS answers (IPv6 then IPv4), mocked `getaddrinfo`, and mocked socket construction with `[OSError('address family unavailable'), response_socket()]`. Calling `_get('http://public.example/')` produced `error: address family unavailable socket attempts: 1`; no second address was tried.

## Boundary assessment

- DNS results are checked in full before connecting, then numeric socket addresses are used directly. The host name remains on `HTTPConnection`/`HTTPSConnection`, retaining HTTP Host and default TLS hostname validation. There is no second DNS lookup through the replaced connection factory. Mixed public/private answer sets fail closed.
- Redirects are rejected rather than followed, and ambient HTTP proxies are not used. HTTP transient retries resolve and validate addresses again. No SSRF or TLS-verification bypass was found in the inspected changes.
- The editor replays each unique nonempty `before` span against the current reconstructed text and compares the entire final text to the submitted edition. This rejects uncovered edits, ambiguous repeated or overlapping matches, and unanchored insertion. Deletion and insertion anchored to surrounding text remain possible. Existing protected-passage and citation checks still run. No complete-ledger bypass was found.
- Historical editions remain stored and hash-checked; the stricter ledger validator is applied to new edit/revision acceptance. No historical record rewrite was introduced.

## Additional meaningful coverage

The existing retry test's name claims bounded retries and renewed public validation, but its two identical public answers do not establish either property. Add cases with a public 503 followed by private DNS (must reject before a second socket) and three transient failures (must stop at three). Add a TLS certificate-verification failure case checking propagation, connection closure, and no HTTP fallback. Add an ordered ledger where the second row changes text created by the first; the present two independent replacements do not prove ordering. These are coverage improvements, not additional observed implementation bugs.

## Verification

`python -m unittest tests.test_support_agents tests.test_chamber_research -v`: 18 tests passed. Direct log: `independent-focused.log`. The socket-construction fallback probe above is the only observed regression. Acceptance remains pending its correction and targeted regression result.

## Correction verified

Follow-up inspection on 2026-11-24 confirms `_connect_public` initializes `sock` before the guarded block, constructs it inside that block, and closes only an initialized socket. The new unavailable-IPv6 regression exercises `_get`, requires two socket constructions, and verifies successful connection to the public IPv4 answer. The P2 finding is resolved.

The coordinator also added private-DNS-on-retry rejection, a three-attempt transient-error ceiling, and TLS certificate failure propagation with connection closure. The ordered ledger test now modifies text introduced by a prior ledger row. Credential delimiters, including empty credentials, are rejected by requiring both parsed credential fields to be absent. These changes address the listed coverage gaps without changing the assessed trust boundary.

Read-back of `critique-corrections-tests.log` confirms 22 focused tests passed in 1.140 seconds. This follow-up was source/test/log inspection; no redundant test run or production edits were made by the reviewer. No remaining findings in this independent review's scope. Live network/account qualification remains outside scope.

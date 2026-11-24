# Independent archive and retention critique

Reviewed the uncommitted implementation and test changes on 2026-11-24. Read-only code review; no implementation edits. Two bounded disposable fixtures under `.chamber-runtime/archive-review-*` were created and cleaned using `TemporaryDirectory`. No production store was moved or purged; no remote was contacted.

## Findings

### P2: Ordinary lock handles prevent eligible Windows stores from moving

`scripts/runtime_retention.py:125` opens each runtime ownership file using ordinary `Path.open("r+b")`, and holds it across `source.rename(dest)` at line 241. On this Windows host the open handle prevents the containing directory rename. The exception is swallowed at line 243, yielding an empty moved list. Closed broker/supervisor stores normally retain their ownership files, so this affects the ordinary completed-store path, even with no active writer.

Reproduction: create `agents-20261101` and `agents-20261116`, each with `result.json` containing `{"phase":"closed"}` and a one-byte `runtime.lock`; age all directory/file mtimes by 30 and 10 days. `build_plan(scan(root), 7 * 86400)` returns one candidate. `apply_plan(root, plan)` returns `[]` and leaves the older source in place. Exact observed results are in `independent-repros.json`.

The implementation report mentions retaining platforms unable to rename locked files, but that limitation disables the intended normal operation on the primary supported host. Keep the ownership guarantee while using Windows handles that permit rename, or coordinate a lifecycle lock outside the moved directory with normal writers. Do not merely close source locks before rename. Add an actual Windows idle-owner success test, alongside the existing active-owner refusal test, and report retained/error reasons instead of silently presenting zero moves as an ordinary success. Existing success fixtures omit ownership files and miss this regression.

### P2: Successful isolation output is never recognized as complete

`scripts/runtime_retention.py:88` requires `protocol == "passed"` and `recovery == "passed"` for every `verification.json`. The actual isolation writer emits `{"status":"passed", ...}` to that filename (`scripts/chamber_isolation.py:399-407`). The `isolation.json` fallback does not match the writer. Thus all ordinary successful isolation stores are retained indefinitely, contrary to the implementation report's claim that current writer completion formats are supported.

Reproduction: create two aged, classified `isolation-YYYYMMDD` directories with `verification.json` shaped like the isolation report (`status`, `image_id`, `receipts`). Both are classified but have `settled == false`; no retention candidate is produced. Exact results are in `independent-repros.json`.

Recognize the two actual verification formats, preferably by their producer/store family, while retaining unknown or partial records. Test the actual isolation report filename and fields, rather than a generic complete receipt.

## Other reviewed boundaries

No additional actionable regression found in the fresh purge reference logic. It validates receipt destination scope, explicitly fetches the recorded branch into a unique ref, requires publication ancestry, passes the immutable fetched commit to byte verification, and removes the temporary ref. This avoids dependence on the current checkout branch or stale/mutable `origin/<branch>` references. Unavailable and deleted remotes are covered by the worker's tests; those tests were reviewed, not rerun here.

Containment checks reject link/reparse ancestors and descendants before ordinary store moves. Source signatures, descendant activity and completion are rechecked under source ownership locks; keeper existence/signature/completion are rechecked. These are conservative trusted-coordinator checks, not arbitrary concurrent-writer isolation. No real purge or retention operation was performed during this review.

The two findings are functionality regressions that retain data, not demonstrated data loss. Address them before claiming Windows retention and isolation-store retention are complete.

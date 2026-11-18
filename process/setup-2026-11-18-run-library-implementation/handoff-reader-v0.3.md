# Reader implementation handoff v0.3

Supersedes v0.2 for the final navigation repair and build. Earlier handoffs remain unchanged.

Added bidirectional stage/event navigation derived only from `stages[*].event_ids`. Each stage page displays its recorded `event_join_rule`; each linked timeline event now opens the matching exact stage prompt. Candidate disclosures preserve full candidate text and link to the corresponding event and any stage matched by the same event ID. The S65 journey now reaches its recorded `final-candidates-humanists` prompt and retains return links to the citing justice passages.

Verification:

```powershell
python -m unittest tests.test_run_library_web -q
```

Exit 0: 5 tests passed in 11.997 seconds. The suite now checks the event-to-stage reverse link, the stage join rule, and exact candidate text along with the prior text, raw-byte, safety, hash and local-route checks.

Fresh CLI build:

```powershell
python -m scripts.run_library_web --output M:/Coding_Projects/ai_ap_outcomes/.chamber-runtime/run-library-reader-ask-002-v1-final-v3
```

Exit 0; `run_id=ask-002`, 816 files. Manifest SHA-256: `6780fd8a6c3e9ffff064ea41737fc5b455ff28f040879bcd8061c648ef89df4e`.

Open `M:/Coding_Projects/ai_ap_outcomes/.chamber-runtime/run-library-reader-ask-002-v1-final-v3/index.html` for the static offline edition. Browser inspection remains blocked by the coordinator’s URL-confidence refusal/browser-host availability; no bypass was attempted. Theme, narrow-screen, zoom, keyboard and print browser checks remain unverified. Destination filing remains coordinator-owned; this worker performed no Notion, GitHub, Git Sync or GitBook write/read-back.

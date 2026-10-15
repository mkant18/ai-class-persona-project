# Failed scripted transport check v0.1

Command: `python -m scripts.chamber_verify --output process/chamber00/transport-check-v0.1`.
Observed after the independent initial/clerk steps and cross-chamber denial: `TypeError: verify.<locals>.call() got multiple values for argument 'actor'` at the spoofed-actor probe. Harness helper used the same keyword as the malicious request field. No model worker or secure case ran.

Corrected helper parameter to identity and added per-call receipts and failure-path journal capture before rerunning under v0.2. This first attempt's temporary journal was removed by temporary-directory cleanup; its partial exact request receipts were not saved. This is an archival limitation, not a recovered success. harness-reconstructed.py reverses the known v0.2 patch to reconstruct the failed implementation; the original file's bytes were not independently hashed before editing, so byte identity is unverified. Full suite immediately preceding this attempt: 27 tests, all passed.

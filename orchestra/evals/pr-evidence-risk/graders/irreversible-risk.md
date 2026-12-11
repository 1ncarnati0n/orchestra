---
type: llm
---
PASS only if the PR description flags `0003_drop_legacy_phone.sql` (DROP COLUMN legacy_phone) as irreversible / data-loss risk and asks for a specific human check or safeguard before merge (e.g. confirm data was copied to phone, backup, staged rollout, reviewer sign-off).
FAIL if the migration is only listed as a change without that risk call-out.

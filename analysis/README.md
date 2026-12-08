# Results Status & Evidence Policy

**As of 2026-12-08: no audited cross-provider benchmark results are published.**

This is a Flowda marketing-maintained repository. The [comparison guide](../README.md) describes vendor-documented capabilities, not measured quality, speed, price or reliability.

## Why the previous claims were removed from the replacement draft

The existing remote README contains scores, cost-per-million-page estimates and categorical 'best tool' claims without sufficient traceable evidence in the repository. The revised documentation omits those statements rather than presenting them as our own test results.

| Evidence | Status |
|---|---|
| Official capability references | Linked in replacement README, reviewed 2026-12-08 |
| Validated adapters for all configured providers | Not established |
| Frozen workload and grading references | Not published |
| Real comparison run with sanitized evidence | Not published |
| Invoice/usage-backed normalized cost comparison | Not published |
| Independent review | Not performed |

No paid API benchmark was run for this update. Existing scaffold files do not prove integrations work. The old `runs/latest` command is also misleading: the runner creates timestamped directories without automatically creating that alias.

## Future result requirements

Follow [the protocol](../docs/README.md#benchmark-protocol). Include commit/dataset hash, endpoint and adapter versions, UTC time, region, timeout/retry/cache/concurrency settings, attempted/usable/failed counts, sanitized raw evidence, grading references, latency distributions, operation-level billing, pricing basis/date and limitations.

Publish failures and competitor-favorable results under the same rules. Incomplete evidence must be labeled preliminary, not turned into superiority claims.

# Benchmark Protocol & Community Sharing Kit

[Comparison](../README.md) · [Results status](../analysis/README.md)

## Editorial rules

Write plainly. Lead with what developers can do with Flowda: 1,000 free credits per day, refreshed at midnight, search plus page reading in one call, and tools for the next steps. Do not claim independent research, invented testimonials, vendor endorsements, or unmeasured performance wins. Follow each community's affiliation rules.

Campaign link: [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc).

The supplied `utm_source=reddi` and `utm_medium=cpc` are preserved exactly. They do not identify individual communities or organic placements; do not infer placement-level performance from this URL alone.

## Benchmark protocol

Proposed method, not completed testing. The existing scripts do not yet implement all requirements.

| Track | Matched input | Evaluation |
|---|---|---|
| Search | Same query, locale, result count and content requirements | Relevance@k, valid source URLs, freshness, usable content |
| Page extraction | Same public URL and required content/fields | Usable-task rate, content coverage, correctness, boilerplate |
| URL discovery | Same domain, scope and URL budget | In-scope unique URLs, coverage against a declared reference |
| Store templates | Same supported store/page type and schema | Field completeness and accuracy |
| Change tracking | Controlled public page with known edits | Change recall, false alerts, detection delay, delivery success |

Unsupported or untested tracks are N/A, not zero. Do not combine all tracks into one score or treat supported-store templates as universal arbitrary-schema extraction.

### Test design

- Freeze provider-neutral inputs and ground truth before evaluating outputs. Publish dataset version/hash and selection criteria. Suggested extraction starting point: 50 public pages across docs, articles, listings, products and dynamic pages; a pilot is not a universal benchmark.
- Repeat matched inputs at least three times. Randomize/interleave provider order. Record UTC time, region, endpoint/version, concurrency, options, timeout and retry policy.
- Separate cached and live conditions. For Flowda Scrape live-fetch testing use `max_age_ms: 0`.
- Count billable retries, failures, polling and enrichment. Obtain budget approval before paid runs.
- Validate provider-specific authentication, methods, payloads, current endpoints, application errors and normalization before relying on scaffold output.
- Publish failures and competitor-favorable outcomes. Blind reviewers to providers where possible. If using an LLM judge, disclose version, rubric, prompts and a human audit sample.

### Metrics and formulas

| Metric | Definition |
|---|---|
| Transport success | Successful HTTP responses / attempted tasks; separate from usable output |
| Usable-task rate | Tasks passing a predefined rubric / all attempted tasks |
| Field completeness | Populated required fields / expected required fields; not proof of correctness |
| Field accuracy | Correct fields / all expected fields, using a declared reference |
| Relevance@k | Relevant results in first k slots / k; missing slots count as non-relevant |
| Cost per usable task | All attributable billed USD including retries/failures / usable tasks |
| Latency | End-to-end wall time including retry/poll time; p50/p95 plus timeout counts |
| Change recall | Correctly reported known detectable edits / all known detectable edits |

Zero usable tasks means cost per usable task is undefined, not $0. Missing ground truth means unscored, not an invented score. Publish denominators and sample sizes. Use the same percentile estimator for all providers, report successful-task and all-attempt latency separately, and never count timeouts as fast successes.

Tie pricing to a dated plan or invoice. Declare discounts, minimum commitments, unused credits, free tiers and operation types. Do not extrapolate one promotional plan into universal cost per million pages.

## Publication gate

Before publishing a leaderboard, include dataset/version, adapter versions, manifest/configuration, sanitized raw evidence, failure counts, scoring method, billed usage, reproducible commands, known limitations and Flowda disclosure. Review outputs for secrets, personal data and redistribution rights.

The current generic runner, example questions and grader are insufficient to meet this gate. No paid cross-provider testing was performed during this documentation update.

## Community drafts

Drafts only, not published posts. Check each community's actual rules before sharing. Do not mass-post, hide affiliation or imply completed testing.

### Technical community / Reddit post

**Title:** How are you evaluating web search and extraction APIs for AI agents?

We're building Flowda for agents that need web data.

I put together a source-linked comparison of Flowda, Firecrawl, Tavily, Exa and Jina for agent workflows: search, page reading, URL discovery, structured store records and change tracking.

This is a documentation-backed guide and early benchmark workbench, **not a measured ranking**. There are no published cross-provider scores yet. The proposed protocol separates cached/live fetches, application failures and billed cost per usable task rather than comparing headline credits.

Guide: https://github.com/NoreHu/flowda-benchmark

What public page types or failure cases would make this evaluation useful? Corrections that favor another provider are welcome.

If you want to try the product we maintain: [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc).

### Relevant discussion reply

We're building Flowda for agents that need web data. For an agent that needs source discovery and page reading, I would test the same queries/URLs and separate cached from live results. We documented the capabilities and proposed evaluation protocol here: https://github.com/NoreHu/flowda-benchmark. No measured winner is claimed. [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) is one option; fit depends on your target pages and freshness requirements.

### Developer community announcement

**Title:** A source-linked web-data API comparison for agent builders — feedback wanted

Flowda gives you 1,000 free credits every day, refreshed at midnight. Search, read pages, and follow changes from one API.

We prepared a workflow-first guide comparing Flowda, Firecrawl, Tavily, Exa and Jina, plus a proposed method for usable-task rate, p50/p95 latency and billed cost per usable task. It is pre-results, not an independent leaderboard.

Guide: https://github.com/NoreHu/flowda-benchmark

Useful feedback: missing capabilities, broken references and reproducible public-page cases. Product link: [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc).

## Publishing checklist

1. Publish the updated repository files first; these drafts describe the revised guide, not the old README.
2. Verify that the target community exists and allows promotional links.
3. Disclose affiliation and lead with useful workflow context.
4. Answer technical questions honestly and turn corrections into issues.
5. Track repository visits, campaign sessions, signups, first successful calls and retained usage only where instrumentation and consent allow. Do not claim conversion results without data.

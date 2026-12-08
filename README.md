# Flowda — Web Data for AI Agents

Search the web, turn pages into Markdown, and track changes with one API.

**1,000 free credits every day. Refreshes at midnight.** Build with [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc), then come back tomorrow and keep going.

## Why start with Flowda?

- **A fresh allowance every day** for regular development and experimentation.
- **Search and read in one call** with `extract_content: true`.
- **One API for the next steps:** Scrape, supported-store Templates, Map, and Watch.
- **Works with your agent:** hosted MCP, Agent Skills, CLI, or HTTP.
- **Control freshness:** use `max_age_ms: 0` when you need a live page.

Below: how Flowda compares with Firecrawl, Tavily, Exa, and Jina, what each charges, and where to start.

Try [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) · [Method and community drafts](docs/README.md) · [Results status](analysis/README.md)

## Start free: 1,000 Flowda credits every day

**[flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) offers free usage with 1,000 credits per day, refreshed at midnight.** Try real search and page-reading workflows before paying.

Daily allowance as provided by the Flowda team, December 8, 2026. Reset timezone, rollover rules, and endpoint deductions are not specified here. **Credits are not the same as requests or pages.**

## Pricing, free allowances & price ranking

Checked **2026-12-08**. Prices below are in **USD**, as quoted by the providers; tax and account-specific terms may vary. These are published list prices, not measured cost per successful task.

### Free-use comparison

| Provider | Free allowance | Refresh / scope | Evidence |
|---|---|---|---|
| [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) | **1,000 credits/day** | **Daily, at midnight; timezone unconfirmed** | Operator-supplied policy, 2026-12-08; public-page verification pending |
| Firecrawl | 1,000 credits/month | Monthly; shared across endpoints | [Official pricing](https://www.firecrawl.dev/pricing.md) |
| Tavily | 1,000 credits/month | Monthly | [Official pricing](https://tavily.com/pricing) |
| Exa | $10 credits/month, plus a $10 bonus | Monthly allowance plus bonus; about 2,500 Lite searches/month at the listed base rate | [Official pricing](https://exa.ai/pricing) |
| Jina Reader | Official search-indexed Reader page describes 10M tokens for a new API key | New-key allocation, not a verified recurring allowance; indexed offer marks free tokens non-commercial (CC-BY-NC) | [Reader pricing section](https://jina.ai/reader?referrer=luma); indexed evidence, confirm current checkout terms |

**Flowda's recurring daily allowance is a reason to try it for ongoing development.** Over 30 daily allowance periods, `1,000 × 30 = 30,000` credits are allocated in total. This is **not** a 30,000-credit monthly balance, a rollover promise, or 30,000 API calls. Credits and tokens have different values across providers; do not rank workload capacity by their nominal counts.

### Ranking 1: minimum subscription commitment to start using an advertised free offer

**Joint #1 at $0:** Flowda, Firecrawl, Tavily, Exa, and Jina Reader's advertised free offer. Allowances, commercial-use eligibility, rate limits, and scopes differ. This tie is an entry-price ranking, not a declaration that all offers are equivalent or that Flowda is uniquely cheapest.

### Paid plans and charging standards

| Provider | Published paid entry / model | Charging standard and examples |
|---|---|---|
| [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) | Free daily allowance confirmed by operator; paid rates not supplied | Per-endpoint credit deductions unconfirmed; no paid cost ranking assigned |
| Firecrawl | Hobby **$19/month** for 5,000 credits; annual billing advertised at **$16/month equivalent** | Basic Scrape/Crawl: 1 credit/page. Search: 2 credits per 10 results; scraping results adds scrape costs. JSON format adds 4 credits/page. Hobby top-ups: $5/1,000 credits, paid plan required |
| Tavily | PAYG **$0.008/credit**, or Project **$30/month** for 4,000 credits | Basic Search 1 credit/request; Advanced 2. Basic Extract 1 credit/5 successful URLs; Advanced 2/5. Map 1 credit/10 successful pages, or 2 with instructions. Crawl = Map + Extract |
| Exa | PAYG, no subscription commitment | Lite Search **$4/1,000 requests**, Auto **$7/1,000**, Deep **$12/1,000**, base includes up to 10 results. Contents **$1/1,000 pages per content type**; additional results and summaries can cost extra |
| Jina Reader | Token-based; current numeric top-up price not independently revalidated | Reader output-token usage and search token charging differ. Indexed pricing describes token packages, not a universal per-page rate; excluded from paid per-page ranking |

Additional published plans: Firecrawl Standard **$99/month / 100,000 credits**, Growth **$399 / 500,000**, Scale **$749 / 1,000,000** (month-to-month). Tavily Bootstrap **$100/month / 15,000 credits**, Startup **$220 / 38,000**, Growth **$500 / 100,000**. Annual discounts and commitment terms must be checked separately; rounded advertised annual monthly equivalents should not be multiplied to infer an exact annual invoice.

### Ranking 2: illustrative listed cost per 1,000 basic page reads

**Restricted scope:** only providers with a verified numeric rate for basic reading; excludes free allowances, extras, tax, retries, success-rate differences, and non-reading operations. This is arithmetic on list prices, **not an equal-quality benchmark**.

| Rank in this limited list | Provider and billing basis | Calculation | Listed cost / 1,000 pages |
|---|---|---|---:|
| 1 | Exa Contents, one content type, base rate | `1,000 / 1,000 × $1` | **$1.00** |
| 2 | Tavily Basic Extract, PAYG, full 5-URL groups | `1,000 / 5 × $0.008` | **$1.60** |
| 3 | Firecrawl basic Scrape, fully consumed monthly Hobby allocation | `$19 / 5,000 × 1,000` | **$3.80 allocated average** |
| — | Flowda | Paid credit price and per-page deduction unconfirmed | Not ranked; free allowance available |
| — | Jina Reader | Token/page assumptions and current top-up rate unconfirmed | Not ranked |

Firecrawl's $3.80 figure allocates a **$19 subscription commitment** across all 5,000 included credits; it is not the bill for buying just 1,000 pages. Its Hobby top-up rate is **$5 per 1,000 credits**. Higher-volume plans change the order: fully consuming monthly Standard yields `$99 / 100,000 × 1,000 = $0.99` per 1,000 basic pages, but requires spending $99 and using that allowance. This is why no universal 'cheapest provider' claim is made.

For your actual workload, compare **all attributable billed cost / usable tasks**, including unused plan capacity, retrieval options, failures, retries and required content quality.

Pricing sources: [Firecrawl](https://www.firecrawl.dev/pricing.md), [Tavily plans](https://tavily.com/pricing), [Tavily endpoint deductions](https://docs.tavily.com/documentation/api-credits), [Exa](https://exa.ai/pricing), [Jina Reader](https://jina.ai/reader?referrer=luma). Some Firecrawl web-page sections disagree on Map/Monitor deductions; those operations are not used in the ranking above. Confirm their endpoint-specific rates before budgeting.

## What does Flowda do?

[flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) provides an API for live web search, public-page reading, structured records from supported stores, site URL discovery, and scheduled page-change checks.

| Workflow                    | Documented Flowda capability                                                                           | Boundary to check                                                        |
| --------------------------- | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| Find sources for an agent   | Search web, news, shopping, or academic results; optionally read results using `extract_content: true` | Test relevance and coverage on your own queries                          |
| Convert a page into context | Public-page Scrape with Markdown, optional HTML or links                                               | Public HTTP(S) pages only; not a promise to read every site              |
| Extract store records       | Templates for supported product, search, and listing pages                                             | Supported stores/templates, not universal arbitrary-schema extraction    |
| Discover pages              | Map URLs from sitemaps and links                                                                       | Discovery is not equivalent to recursive crawling and content extraction |
| Track page changes          | Watch with diffs, webhooks, and API retrieval                                                          | Test detection and delivery on your own workload                         |
| Connect an agent            | Hosted MCP, Agent Skills, and CLI                                                                      | These integrations require an API key                                    |

**Freshness:** Flowda Scrape may reuse snapshots up to 48 hours old by default. Set `max_age_ms: 0` for a live fetch. Never present cached-versus-live latency as an equal comparison.

## Choose by workflow

This is a capabilities guide, **not a ranking**. An omitted feature is not proof that a provider lacks it.

| Provider                                                         | Documented capabilities                                                                                       | Shortlist when you need                                         | Validate before choosing                                                  |
| ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------- |
| [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) | Search, Scrape, supported-store Templates, Map, Watch; MCP/Skills/CLI [F1]                                    | Discovery, page reading, and change checks through one provider | Target coverage, template fit, cache behavior, application-level failures |
| Firecrawl                                                        | Search with content, Scrape, interaction; Crawl/Map in API overview; open-source/self-host option \[F2\]\[F3] | Crawling, page interaction, or self-host evaluation             | Hosting differences, dynamic pages, crawl limits, billable operations     |
| Tavily                                                           | Search, Extract, Crawl, Map, cited research [F4]                                                              | Agent search, source gathering, and research                    | Relevance, extraction completeness, crawl settings, billing units         |
| Exa                                                              | Search, Contents, Deep Search, async Agent workflows [F5]                                                     | Highlights, structured research, list-building                  | Coverage, freshness, configuration, async task cost                       |
| Jina Reader                                                      | URL-to-LLM-friendly content; search/SERP workflow described on Reader page [F6]                               | Reader-first URL-to-context integration                         | Output completeness, chosen search API behavior, limits and billing       |

### Flowda vs Firecrawl

Both document search and page-content workflows. Firecrawl also documents crawling, interaction, and self-hosting. Flowda documents supported-store Templates and scheduled Watch alongside Search/Scrape/Map. Separate single-page reading, recursive crawling, and monitoring tests; feature lists do not prove speed or cost advantages.

### Flowda vs Tavily

Both cover search, extraction, and site URL discovery. Tavily also documents Crawl and cited research; Flowda documents supported-store Templates and Watch. For research, measure source relevance and usable content rather than HTTP success alone. Evaluate monitoring as a separate task.

### Flowda vs Exa

Exa documents Search, Contents, Deep Search, and Agent workflows. Flowda combines search/page extraction with Templates, Map, and Watch. Match the task and output requirements: a basic search response is not equivalent to a multi-step research run.

### Flowda vs Jina Reader

Jina Reader focuses on converting supplied URLs into LLM-friendly content and describes a search/SERP workflow. Flowda documents endpoints across search, reading, discovery, supported-store records, and change checks. Endpoint breadth is not proof of higher extraction quality.

## Try one real workflow

1. Open [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc), sign up, and try the console Playground. The homepage says Playground calls do not require creating an API key; signup is still required.
2. Use a real public query or page from your application.
3. Inspect content, freshness, latency, and failures before scaling.

### Search and read results in one call

Create an API key in the console and supply it through an environment variable. This example follows the homepage; it is not a benchmark result.

```bash
curl --request POST 'https://openapi.flowda.ai/v1/search' \
  --header "Authorization: Bearer $FLOWDA_API_KEY" \
  --header 'Content-Type: application/json' \
  --data '{"query":"http caching headers","max_results":3,"extract_content":true}'
```

Check top-level `code`, then `data.success`. A fetch failure may return HTTP 200 with `data.success: false`; HTTP 200 alone is not extraction success.

[Search docs](https://docs.flowda.ai/docs/api/search) · [Agent integrations](https://docs.flowda.ai/docs/agent-tools/overview)

## Benchmark status and code limitations

- No audited cross-provider results, normalized cost comparison, or winner is published.
- The existing `benchmark.py` applies generic POST requests and Bearer authentication. Provider-specific methods, headers, payloads, errors, and output normalization still need validation.
- `providers.json` also lists Context.dev, Bright Data, and Oxylabs. Listed/configurable does not mean tested; they are outside this reviewed comparison.
- Review the example questions and grader: general factual questions alone do not measure extraction quality.
- The runner creates timestamped directories, not an automatic `runs/latest` alias.
- Do not use scaffold output as evidence for a public leaderboard. Follow the [publication gate](docs/README.md#publication-gate).

## Contribute a difficult page or correction

[Open an issue](https://github.com/NoreHu/flowda-benchmark/issues/new) with a public query/URL, expected output, task type, UTC time, endpoint/version, cache settings, and sanitized evidence. Competitor-favorable findings are welcome. Never submit keys, private data, login-protected pages, or requests to bypass access controls. Respect site terms, robots policies, rate limits, copyright, and privacy.

## Official sources

Reviewed 2026-12-08; vendor claims are not independent certification.

- **[F1] Flowda:** [homepage](https://flowda.ai/), [docs](https://docs.flowda.ai/), [agent tools](https://docs.flowda.ai/docs/agent-tools/overview).
- **[F2] Firecrawl:** [introduction](https://docs.firecrawl.dev/introduction).
- **[F3] Firecrawl:** [API overview](https://docs.firecrawl.dev/zh/api-reference/v2-introduction).
- **[F4] Tavily:** [official docs](https://docs.tavily.com/).
- **[F5] Exa:** [official docs](https://exa.ai/docs).
- **[F6] Jina:** [Reader API](https://jina.ai/reader/).

The pricing section uses published list rates, not measured cost per successful task. Normalize operation types, retries, cache settings, and plan commitments for your own workload.

## Attribution and license

The original scaffold cited [cloro-dev/web-search-api-benchmark](https://github.com/cloro-dev/web-search-api-benchmark) as inspiration; this does not imply affiliation or endorsement. Preserve the repository's existing [MIT license](LICENSE). Vendor names and trademarks belong to their owners.

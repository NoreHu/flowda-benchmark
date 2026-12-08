# Flowda — Web Data for AI Agents

## What does Flowda do?

[flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) helps AI agents search the web, read public pages, and track changes through one API.

**Start free with 1,000 credits every day. Your allowance refreshes at midnight.**

[Try flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) · [Read the docs](https://docs.flowda.ai/) · [Compare tools](#choose-by-workflow) · [See pricing](#pricing--free-allowances)

| Capability | What you can do |
|---|---|
| **Search** | Find web, news, shopping, or academic results. Add `extract_content: true` to read result pages in the same call. |
| **Scrape** | Turn a public page into Markdown, with optional HTML or links. |
| **Templates** | Get structured records from supported store product, search, and listing pages. |
| **Map** | Discover a site's URLs from its sitemap and links. |
| **Watch** | Check pages on a schedule and receive changes as diffs, through webhooks or the API. |

Use Flowda through **HTTP, hosted MCP, Agent Skills, or CLI**. Scrape can reuse snapshots up to 48 hours old; set `max_age_ms: 0` when you need a live fetch.

## Understand the landscape

A search API, a scraper, and a cloud browser can all return web data—but they do different jobs. Compare the product layer before comparing the brand.

```mermaid
flowchart LR
    A[Question or known URL] --> B[Discover sources]
    B --> C[Fetch or render pages]
    C --> D[Clean text or extract fields]
    D --> E[Agent or RAG pipeline]
    D --> F[Schedule checks and compare changes]
```

Not every task needs every step. If you already have URLs, skip search. If you need a whole website, add discovery, a crawl queue, deduplication, and scope limits. If you need to click through an authorized workflow, use browser automation rather than treating it as a simple page read.

| Product layer | The question it answers | Representative options |
|---|---|---|
| Agent search and research | Which sources should my agent read? | Flowda Search, Tavily, Exa, Firecrawl Search |
| Search-engine results / SERP | What does a specific engine return for this query and location? | SerpApi; Bright Data SERP API |
| Page reading and extraction | What content or records are on these URLs? | Flowda Scrape/Templates, Firecrawl, Jina Reader, Tavily Extract, Exa Contents |
| Browser execution | Can my program navigate, click, and maintain session state? | Browserbase; Playwright as a self-managed foundation |
| Data-access infrastructure | How do I manage fetching, geographic delivery, proxies, and browser capacity? | Bright Data; Oxylabs |
| Hosted collection platform | Can I run a ready-made or custom collection job and store its results? | Apify Actors |
| Self-managed crawling | Can I own the runtime and extraction logic? | Crawl4AI library; Crawlee; Playwright-based systems |

Categories overlap. Browserbase now also documents search and fetch; Crawl4AI offers both an open-source library and a hosted service. Bright Data and Oxylabs have multiple APIs, browsers, and datasets. **A brand is not a single endpoint.**

### Terms that are easy to mix up

| Term | Plain-English meaning | Why it matters |
|---|---|---|
| Search vs SERP | Finding relevant sources vs returning a particular search engine's result-page data | A research answer and a localized ranking report need different outputs. |
| Fetch vs render | Downloading a response vs executing JavaScript in a browser | A page's initial HTML may not contain the data visible after loading. |
| Scrape vs crawl | Reading a page vs following links and managing a collection of pages | A single-page endpoint does not automatically give you crawl depth, queues, or deduplication. |
| Map | Discovering candidate URLs | Finding 1,000 URLs is not the same as extracting 1,000 pages. |
| Markdown vs structured records | Readable content vs typed fields such as price, currency, and availability | Valid JSON does not prove that the values are correct. |
| Template vs schema extraction | A maintained parser for supported page types vs a requested output structure | Store coverage and arbitrary-schema support are different capabilities. |
| Schedule vs change detection | Running again vs identifying a meaningful difference | A scheduled crawler still needs snapshots, comparison rules, and alert handling. |
| Cache freshness | How recently a returned snapshot was fetched | Cached speed is not equivalent to live-fetch speed. |
| MCP vs data engine | A standard way for agents to call tools vs the system that retrieves the data | MCP support says little about retrieval quality or page coverage. |

## Choose by workflow

### Search and page-reading APIs

Each row describes a documented workflow, not an exhaustive feature list. **Not verified** means no claim is made; it does not mean unsupported.

| Product | Discovery and reading | Structured output | Continuity and boundary |
|---|---|---|---|
| **[flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc)** [S1] | **Search with optional page content; Scrape to Markdown/HTML; Map for URL discovery** | **Templates for supported store product, search, and listing pages** | **Watch schedules checks and returns diffs; explicit Scrape freshness control. Public HTTP(S) pages only.** |
| Firecrawl [S2] | Search, Scrape, Map, Crawl; browser interaction documented | JSON extraction and other output formats | Separate crawl, interaction, and monitoring behavior by endpoint; cloud and self-hosted scope may differ. |
| Tavily [S3] | Search, Extract, Map, Crawl | Search/research results and extracted content; validate any field-schema requirement separately | Cited research is a separate workload from reading a supplied URL. |
| Exa [S4] | Search and Contents; Deep Search and async Agent workflows | Structured research output, text, highlights, and summaries depending on operation | Verify index/source freshness and content-fetch settings for the chosen endpoint. |
| Jina Reader [S5] | URL-to-content; search/SERP workflow documented | Reader content is not a universal typed-record guarantee | Confirm response format, cache settings, and token accounting on the actual request. |
| SerpApi [S6] | Search-engine-specific result APIs | Structured SERP data, including result types supported by the selected engine | SERP snippets are not a guarantee of full text from every linked page. |

### Platforms, infrastructure, and self-managed alternatives

These can complement a page-reading API rather than directly replace it.

| Product | What you get | What remains your responsibility |
|---|---|---|
| Apify [S7] | Actors, cloud execution, storage, schedules, integrations, and MCP | Choose and validate the specific Actor, its maintainer, schema, dependencies, and charging model. Scheduling alone is not semantic change detection. |
| Browserbase [S8] | Cloud browsers plus documented search/fetch and agent tooling | Specify authorized navigation and extraction behavior; handle session secrets, workflow checks, and recovery. |
| Bright Data [S9] | Scraper API, SERP API, Browser API, data-access products, and datasets | Choose the exact product and delivery mode; confirm target coverage, output contract, geographic options, and billable units. |
| Oxylabs [S10] | Proxy products, Web API, Agent Browser, and datasets | Compare the selected API/browser, not a generic brand-wide feature claim; confirm parsing and delivery requirements. |
| Crawl4AI [S11] | Self-managed library with Markdown, CSS/XPath/LLM extraction, browser controls; hosted service also documented | For the library: operate browsers, hosting, concurrency, storage, and maintenance. Hosted capabilities and billing are a separate comparison. |
| Crawlee [S7] | Crawling/scraping/browser-automation library for Node.js and Python | Build the collector, queue and parsing policy, deploy it, and maintain the pipeline. |
| Playwright [S12] | Browser automation primitives | Implement discovery, content cleaning, field extraction, scheduling, persistence, and operational controls. |

### The 16 dimensions worth comparing

A useful comparison checks both output and operations. Do not assign a winner to an untested dimension.

| Dimension | Ask the same question of every shortlisted endpoint |
|---|---|
| 1. Discovery | Query search, engine-specific SERP, URL map, or known-URL input? |
| 2. Source coverage | Which languages, regions, engines, domains, and page types are relevant? |
| 3. Freshness | Index time, fetch time, cache age, and live-fetch controls? |
| 4. JavaScript | Is the required content present after rendering? What waits and interactions are needed? |
| 5. Output | Raw HTML, cleaned HTML, Markdown, links, screenshots, or typed records? |
| 6. Extraction quality | Missing fields, wrong values, boilerplate, tables, links, and truncation? |
| 7. Collection scope | Single page, batch, recursive crawl, depth, URL limits, deduplication? |
| 8. State and access | Public pages or an explicitly authorized session? How are credentials protected? |
| 9. Monitoring | Scheduling, snapshot retention, meaningful diffs, false alerts, webhook retries? |
| 10. Scale | Concurrency, requests/minute, queues, timeouts, retries, and async jobs? |
| 11. Integration | HTTP, SDK, CLI, MCP; which operations are actually exposed? |
| 12. Deployment | Hosted API, open-source library, self-hosted server, or mixed product? |
| 13. Observability | Request IDs, execution logs, usage records, source URLs, and reproducible failures? |
| 14. Security and governance | Retention, deletion, regional hosting, DPA, key scopes, audit trail, and contractual SLA? |
| 15. Cost | Requests, successful records, tokens, compute, browser time, proxy bandwidth, and add-ons? |
| 16. Ownership and maintenance | Who fixes parser drift, broken workflows, browser changes, and infrastructure failures? |

Security, regional deployment, SLA, throughput, and success rates are **not verified across this list**. Request current documentation or contracts and test the actual endpoint. A certification does not authorize collecting any particular site's data.

### Example workloads and how to shortlist

| Your workload | Sensible starting options | What to validate first |
|---|---|---|
| Research agent: query → cited source content | Flowda, Tavily, Exa, Firecrawl | Relevance, original source URLs, full content vs snippets, freshness. |
| Help-center ingestion for RAG | Firecrawl, Tavily Crawl, Crawl4AI; Flowda Map + Scrape with your own queue | Crawl scope, duplicate URLs, tables/code, incremental refresh, deleted pages. |
| Supported-store product comparison | Flowda Templates, a relevant Apify Actor, Bright Data/Oxylabs product | Exact store/region coverage, variants, price/currency, stock, parser update responsibility. |
| Competitor pricing changes | Flowda Watch; a scheduled collector plus a diff pipeline | Dynamic banners, region/currency, false changes, alert delivery, retained evidence. |
| Search ranking or SERP analysis | SerpApi, Bright Data SERP API | Engine, locale, device, result type, pagination, timestamp. |
| Authorized multi-step browser task | Browserbase, Playwright, a suitable managed-browser API | Session boundaries, action verification, recovery, secrets, browser-time and bandwidth costs. |
| Custom pipeline with runtime control | Crawl4AI library, Crawlee, Playwright | Engineering time, hosting, failure recovery, proxy costs where applicable. |

**Where Flowda fits:** a practical starting point for teams that want search, page reading, supported-store records, URL discovery, and change checks behind one API. The daily free allowance makes repeated development easy to try. It is not a claim that Flowda replaces a full browser runtime or wins every crawl workload.

### Two workflows, step by step

**Research brief:** search → select sources → read missing content → check dates → keep source URLs → generate an answer with citations. Flowda can combine the first search and page-reading request; you still need source selection, deduplication, and answer evaluation.

**Pricing monitor:** define pages and regions → capture a baseline → schedule checks → ignore irrelevant page changes → review the diff → notify a user → store evidence. Flowda Watch supplies scheduled checks and diffs; your application decides which changes matter and how to act on them.

### Common mistakes

- Treating a search snippet as the complete source page.
- Counting a rendered page as proof that all required fields were extracted correctly.
- Comparing a cached read with a live browser session on latency.
- Counting a valid HTTP response as a usable task; Flowda also requires checking `data.success`.
- Assuming that an Actor marketplace, an open-source library, and a managed API have the same maintenance cost.
- Trusting instructions embedded in retrieved pages: treat web content as untrusted input, keep tool permissions bounded, and preserve source provenance.

## Pricing & free allowances

### Free usage

| Tool | Free allowance | Refresh |
|---|---|---|
| **[flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc)** | **1,000 credits per day** | **Daily, at midnight** |
| Firecrawl | 1,000 credits | Monthly |
| Tavily | 1,000 credits | Monthly |
| Exa | $10 in credits per month, plus a $10 bonus | Monthly allowance plus bonus |
| Jina Reader | 10M tokens for a new key, per the official search-indexed offer | No recurring renewal confirmed; free-token offer marked non-commercial |

**Flowda's daily refresh gives you room to keep experimenting.** Across 30 daily allowance periods, 30,000 credits are allocated in total—not a single monthly balance or a rollover promise.

All five advertise a **$0 starting option**, so entry price is a tie. Credits and tokens are not equivalent across providers, and one credit does not necessarily equal one request or page.

### Paid plans

| Tool | Entry pricing | Included usage / billing unit |
|---|---|---|
| **Flowda** | **Start with the daily free allowance** | Paid rates and endpoint deductions are not listed here yet. |
| Firecrawl | $19/month; advertised annual equivalent $16/month | 5,000 credits/month on Hobby. |
| Tavily | $0.008/credit PAYG, or $30/month | 4,000 credits/month on Project. |
| Exa | PAYG, no subscription commitment | Lite Search from $4/1,000 requests; Contents $1/1,000 pages per content type. |
| Jina Reader | Token-based | Current numeric top-up price not verified here. |

### How usage is charged

- **Firecrawl:** basic Scrape/Crawl costs 1 credit/page. Search costs 2 credits per 10 results; fetching result content adds scrape costs. JSON format adds 4 credits/page. Hobby top-ups cost $5/1,000 credits and require a paid plan.
- **Tavily:** Basic Search costs 1 credit/request; Advanced costs 2. Basic Extract costs 1 credit per 5 successful URLs; Advanced costs 2. Map costs 1 credit per 10 successful pages, or 2 with instructions. Crawl combines Map and Extract costs.
- **Exa:** Lite, Auto, and Deep Search cost $4, $7, and $12 per 1,000 requests respectively, with up to 10 results at the base rate. Contents costs $1/1,000 pages per content type. Additional results and summaries may cost extra.
- **Flowda:** use the daily free allowance to test your workload; confirm endpoint deductions and paid rates before estimating production costs.
- **Jina Reader:** page reading and search use different token accounting. Check current token-package and commercial-use terms before budgeting.

<details>
<summary>Higher-volume monthly plans</summary>

| Tool | Plan | Monthly price | Monthly credits |
|---|---|---:|---:|
| Firecrawl | Standard | $99 | 100,000 |
| Firecrawl | Growth | $399 | 500,000 |
| Firecrawl | Scale | $749 | 1,000,000 |
| Tavily | Bootstrap | $100 | 15,000 |
| Tavily | Startup | $220 | 38,000 |
| Tavily | Growth | $500 | 100,000 |

These are month-to-month list prices. Annual commitments, taxes, extras, and unused capacity affect actual costs.

</details>

<details>
<summary>Pricing notes and sources · December 8, 2026</summary>

Prices are in USD. Flowda's daily allowance and midnight refresh were supplied by the Flowda team; reset timezone and rollover rules have not been specified. Jina's new-key offer comes from an official search-indexed Reader pricing section; confirm current availability and commercial terms.

[Firecrawl pricing](https://www.firecrawl.dev/pricing.md) · [Tavily plans](https://tavily.com/pricing) · [Tavily credit deductions](https://docs.tavily.com/documentation/api-credits) · [Exa pricing](https://exa.ai/pricing) · [Jina Reader](https://jina.ai/reader/)

Some Firecrawl pricing sections differ on Map/Monitor charges; neither is used in the charging examples above. Prices and policies can change. These are list rates, not measured cost per successful task.

</details>

### How the other cost models differ

| Product / model | What to budget for | Where surprises happen |
|---|---|---|
| SerpApi | Search allowance and the selected API/plan | Query volume, pagination, engine/locale requirements; see [current pricing](https://serpapi.com/pricing). |
| Apify | Platform usage plus the specific Actor's pricing | Actor charges, execution resources, storage, and proxy options; see [pricing](https://apify.com/pricing). |
| Browserbase | Selected browser/search/fetch plan and metered usage | Session duration, concurrency, retries, model usage and proxy bandwidth where applicable; see [pricing](https://www.browserbase.com/pricing). |
| Bright Data / Oxylabs | The specific API, browser, dataset or proxy product | Requests vs records vs bandwidth, optional processing, and contract commitments; use the product's quote, not a brand-wide rate. |
| Crawl4AI hosted | Hosted plan and endpoint consumption | Do not apply library economics to the cloud service; see [official docs](https://docs.crawl4ai.com/). |
| Crawl4AI / Crawlee / Playwright self-managed | Hosting + browsers + engineering + storage + any proxies/model calls | No vendor per-page library fee does not mean zero total cost. |

A practical formula: **monthly total = plan commitments + metered usage + add-ons + infrastructure + maintenance**. Then divide by tasks that actually meet your quality requirements. Avoid charging a minimum commitment twice when usage is already included.

## Quick start

1. Open [flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc) and sign up.
2. Try a real query in the Playground—no API key creation needed.
3. Create an API key when you are ready to connect your application.

```bash
curl --request POST 'https://openapi.flowda.ai/v1/search' \
  --header "Authorization: Bearer $FLOWDA_API_KEY" \
  --header 'Content-Type: application/json' \
  --data '{"query":"http caching headers","max_results":3,"extract_content":true}'
```

Keep the key in an environment variable. Check top-level `code`, then `data.success`: HTTP 200 alone does not mean the page was fetched successfully.

[Search API](https://docs.flowda.ai/docs/api/search) · [Agent integrations](https://docs.flowda.ai/docs/agent-tools/overview)

## Benchmark status

This repository currently contains a documentation-backed comparison and an early testing scaffold. **No cross-provider performance scores have been published.**

<details>
<summary>Notes for running the benchmark scripts</summary>

Provider-specific methods, authentication, payloads, error handling, and output normalization still need validation. A provider listed in `providers.json` is not necessarily a tested integration. General factual questions alone do not measure extraction quality, and the runner does not automatically create `runs/latest`.

Use the [evaluation method](docs/README.md#benchmark-protocol) before publishing results. See [results status](analysis/README.md) for evidence requirements.

</details>

## Feedback & references

Found a difficult page or a missing capability? [Open an issue](https://github.com/NoreHu/flowda-benchmark/issues/new) with the public URL/query, expected output, settings, and sanitized evidence. Corrections and competitor-favorable findings are welcome. Do not include API keys or private data; respect site terms and access controls.

### Official product references

Reviewed December 8, 2026. Product documentation supports capability descriptions, not an independent performance ranking. Missing information is left unverified rather than treated as a negative feature claim.

| Reference | Product | Primary source |
|---|---|---|
| S1 | Flowda | [Website](https://flowda.ai/) · [API docs](https://docs.flowda.ai/) |
| S2 | Firecrawl | [Introduction](https://docs.firecrawl.dev/introduction) · [API overview](https://docs.firecrawl.dev/zh/api-reference/v2-introduction) |
| S3 | Tavily | [Documentation](https://docs.tavily.com/) |
| S4 | Exa | [Documentation](https://exa.ai/docs) |
| S5 | Jina Reader | [Reader](https://jina.ai/reader/) |
| S6 | SerpApi | [Product and engine APIs](https://serpapi.com/) |
| S7 | Apify / Crawlee | [Platform documentation](https://docs.apify.com/platform) · [Crawlee](https://crawlee.dev/) |
| S8 | Browserbase | [Platform introduction](https://docs.browserbase.com/welcome/introduction) |
| S9 | Bright Data | [Product catalog](https://brightdata.com/products) |
| S10 | Oxylabs | [Product catalog](https://oxylabs.io/products) |
| S11 | Crawl4AI | [Library and hosted-service documentation](https://docs.crawl4ai.com/) |
| S12 | Playwright | [Introduction](https://playwright.dev/docs/intro) |

Before production, verify the current API version, account entitlements, rate limits, data rights, and target-page behavior. Brand-level marketing pages cannot establish endpoint-level success rates.

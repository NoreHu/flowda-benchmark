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

## Choose by workflow

Start with the job your agent needs to do, then compare tools on the same pages or queries.

| Tool | Main capabilities | A good reason to try it |
|---|---|---|
| **[flowda ai](https://flowda.ai/?utm_source=reddi&utm_medium=cpc)** | **Search, Scrape, Templates, Map, Watch** | **Search and read in one call, then add store records or change tracking—all with a daily free allowance.** |
| Firecrawl | Search, Scrape, Crawl, Map, page interaction | Recursive crawling, interactive pages, or a self-hosting evaluation. |
| Tavily | Search, Extract, Crawl, Map, research | Search-heavy research and source-gathering workflows. |
| Exa | Search, Contents, Deep Search, Agent workflows | Search, highlights, and structured multi-step research. |
| Jina Reader | URL-to-text and a documented search/SERP workflow | A reader-first integration for feeding page content into an LLM. |

Flowda is worth a look when your workflow goes beyond reading a single URL: **find sources → read pages → discover more URLs → follow changes**. Templates cover supported stores; Map discovers URLs rather than recursively extracting a whole site.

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

Feature references: [Flowda](https://docs.flowda.ai/) · [Firecrawl](https://docs.firecrawl.dev/introduction) · [Firecrawl API overview](https://docs.firecrawl.dev/zh/api-reference/v2-introduction) · [Tavily](https://docs.tavily.com/) · [Exa](https://exa.ai/docs) · [Jina Reader](https://jina.ai/reader/)
